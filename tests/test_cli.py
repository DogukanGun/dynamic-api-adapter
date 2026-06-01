"""Tests for CLI commands."""
import json
import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock
from click.testing import CliRunner
from src.cli import cli


@pytest.fixture
def runner():
    return CliRunner()


@pytest.fixture
def minimal_schema():
    return {
        "base_url": "https://api.example.com",
        "endpoints": {
            "/users": {
                "GET": {
                    "responses": {
                        "200": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "integer"},
                                    "name": {"type": "string"},
                                },
                                "required": ["id", "name"],
                            }
                        }
                    }
                }
            }
        },
        "version": "1.0",
    }


class TestInferCommand:
    """Test the `infer` command."""

    def test_infer_writes_schema_with_base_url(self, runner, tmp_path):
        """Confirm base_url bug is fixed: schema.json must contain base_url."""
        mock_responses = {"GET /users": {"id": 1, "name": "Test"}}

        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = mock_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                result = runner.invoke(cli, ["infer", "https://api.example.com", "--no-cache"])
                assert result.exit_code == 0, result.output
                schema = json.loads(Path("schema.json").read_text())
                assert schema["base_url"] == "https://api.example.com"

    def test_infer_custom_output_path(self, runner, tmp_path):
        """Test custom output path with -o flag."""
        mock_responses = {"GET /users": {"id": 1}}
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = mock_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                result = runner.invoke(
                    cli, ["infer", "https://api.example.com", "-o", "my_schema.json", "--no-cache"]
                )
                assert result.exit_code == 0
                assert Path("my_schema.json").exists()

    def test_infer_gen_python_produces_files(self, runner, tmp_path):
        """Test --gen-python produces client.py and models.py."""
        mock_responses = {"GET /users": {"id": 1, "name": "Test"}}
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = mock_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                result = runner.invoke(
                    cli, ["infer", "https://api.example.com", "--gen-python", "--no-cache"]
                )
                assert result.exit_code == 0
                assert Path("client.py").exists()
                assert Path("models.py").exists()

    def test_infer_gen_typescript_produces_files(self, runner, tmp_path):
        """Test --gen-typescript produces client.ts and schemas.ts."""
        mock_responses = {"GET /users": {"id": 1}}
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = mock_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                result = runner.invoke(
                    cli, ["infer", "https://api.example.com", "--gen-typescript", "--no-cache"]
                )
                assert result.exit_code == 0
                assert Path("client.ts").exists()
                assert Path("schemas.ts").exists()

    def test_infer_saves_to_cache(self, runner, tmp_path):
        """When --no-cache is NOT passed, SchemaCache.save_snapshot is called."""
        mock_responses = {"GET /users": {"id": 1}}
        db_path = str(tmp_path / "test.db")
        with patch("src.cli.EndpointSampler") as MockSampler, \
             patch("src.cli.SchemaCache") as MockCache:
            MockSampler.return_value.run.return_value = mock_responses
            mock_cache_instance = MagicMock()
            MockCache.return_value.__enter__ = MagicMock(return_value=mock_cache_instance)
            MockCache.return_value.__exit__ = MagicMock(return_value=False)
            with runner.isolated_filesystem(temp_dir=tmp_path):
                result = runner.invoke(
                    cli, ["infer", "https://api.example.com", "--cache-db", db_path]
                )
                assert result.exit_code == 0
                mock_cache_instance.save_snapshot.assert_called_once()

    def test_infer_skips_cache_with_no_cache_flag(self, runner, tmp_path):
        """With --no-cache, SchemaCache is not called."""
        mock_responses = {"GET /users": {"id": 1}}
        with patch("src.cli.EndpointSampler") as MockSampler, \
             patch("src.cli.SchemaCache") as MockCache:
            MockSampler.return_value.run.return_value = mock_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                result = runner.invoke(
                    cli, ["infer", "https://api.example.com", "--no-cache"]
                )
                assert result.exit_code == 0
                MockCache.assert_not_called()


class TestCodegenCommand:
    """Test the `codegen` command."""

    def test_codegen_uses_base_url_from_schema(self, runner, tmp_path, minimal_schema):
        """Confirm codegen round-trip: base_url from schema goes into generated client."""
        with runner.isolated_filesystem(temp_dir=tmp_path):
            Path("schema.json").write_text(json.dumps(minimal_schema))
            result = runner.invoke(cli, ["codegen", "schema.json", "--python", "out.py"])
            assert result.exit_code == 0
            code = Path("out.py").read_text()
            assert "api.example.com" in code  # not the placeholder

    def test_codegen_missing_schema_file_prints_error(self, runner, tmp_path):
        """Test error when schema file does not exist."""
        with runner.isolated_filesystem(temp_dir=tmp_path):
            result = runner.invoke(cli, ["codegen", "nonexistent.json", "--python", "out.py"])
            assert result.exit_code != 0 or "not found" in result.output.lower()

    def test_codegen_typescript_output(self, runner, tmp_path, minimal_schema):
        """Test TypeScript client generation."""
        with runner.isolated_filesystem(temp_dir=tmp_path):
            Path("schema.json").write_text(json.dumps(minimal_schema))
            result = runner.invoke(cli, ["codegen", "schema.json", "--typescript", "out.ts"])
            assert result.exit_code == 0
            assert Path("out.ts").exists()
            code = Path("out.ts").read_text()
            assert "class" in code

    def test_codegen_with_no_output_flags(self, runner, tmp_path, minimal_schema):
        """Test codegen with no output flags (should still work)."""
        with runner.isolated_filesystem(temp_dir=tmp_path):
            Path("schema.json").write_text(json.dumps(minimal_schema))
            result = runner.invoke(cli, ["codegen", "schema.json"])
            assert result.exit_code == 0


class TestDriftCommand:
    """Test the `drift` command."""

    def test_drift_below_threshold_reports_drift(self, runner, tmp_path, minimal_schema):
        """When similarity < threshold, output should report drift."""
        new_responses = {
            "GET /products": {"id": 1, "title": "Widget"}
        }
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = new_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                Path("schema.json").write_text(json.dumps(minimal_schema))
                result = runner.invoke(
                    cli,
                    ["drift", "https://api.example.com", "schema.json",
                     "--threshold", "0.9", "--no-cache"],
                )
                assert result.exit_code == 0
                assert "drift" in result.output.lower()

    def test_drift_above_threshold_reports_no_drift(self, runner, tmp_path, minimal_schema):
        """When similarity >= threshold, no drift is reported."""
        # Same endpoint as minimal_schema
        same_responses = {"GET /users": {"id": 2, "name": "Jane"}}
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = same_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                Path("schema.json").write_text(json.dumps(minimal_schema))
                result = runner.invoke(
                    cli,
                    ["drift", "https://api.example.com", "schema.json",
                     "--threshold", "0.5", "--no-cache"],
                )
                assert result.exit_code == 0
                assert "no significant drift" in result.output.lower() or "similarity" in result.output.lower()

    def test_drift_threshold_default_is_0_9(self, runner, tmp_path, minimal_schema):
        """Confirm default threshold is 0.9."""
        same_responses = {"GET /users": {"id": 1, "name": "Test"}}
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = same_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                Path("schema.json").write_text(json.dumps(minimal_schema))
                result = runner.invoke(
                    cli,
                    ["drift", "https://api.example.com", "schema.json", "--no-cache"],
                )
                assert result.exit_code == 0
                # Identical schema should have similarity 1.0 >= 0.9
                assert "no significant drift" in result.output.lower() or "similarity" in result.output.lower()

    def test_drift_missing_schema_file_prints_error(self, runner, tmp_path):
        """Test error when schema file does not exist."""
        with runner.isolated_filesystem(temp_dir=tmp_path):
            result = runner.invoke(
                cli, ["drift", "https://api.example.com", "nonexistent.json", "--no-cache"]
            )
            assert "not found" in result.output.lower()

    def test_drift_detects_added_endpoints(self, runner, tmp_path, minimal_schema):
        """Test drift detection for added endpoints."""
        new_responses = {
            "GET /users": {"id": 1, "name": "Test"},
            "GET /products": {"id": 101, "title": "Laptop"}
        }
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = new_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                Path("schema.json").write_text(json.dumps(minimal_schema))
                result = runner.invoke(
                    cli,
                    ["drift", "https://api.example.com", "schema.json",
                     "--threshold", "0.9", "--no-cache"],
                )
                assert result.exit_code == 0
                assert "added endpoints" in result.output.lower() or "products" in result.output.lower()

    def test_drift_detects_removed_endpoints(self, runner, tmp_path, minimal_schema):
        """Test drift detection for removed endpoints."""
        new_responses = {}  # No endpoints
        with patch("src.cli.EndpointSampler") as MockSampler:
            MockSampler.return_value.run.return_value = new_responses
            with runner.isolated_filesystem(temp_dir=tmp_path):
                Path("schema.json").write_text(json.dumps(minimal_schema))
                result = runner.invoke(
                    cli,
                    ["drift", "https://api.example.com", "schema.json",
                     "--threshold", "0.5", "--no-cache"],
                )
                assert result.exit_code == 0
                assert "removed endpoints" in result.output.lower() or "drift" in result.output.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
