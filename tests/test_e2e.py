"""End-to-end tests against real public APIs."""
import pytest
import httpx

pytestmark = pytest.mark.integration


class TestJSONPlaceholderE2E:
    """Test schema inference against JSONPlaceholder API."""

    BASE_URL = "https://jsonplaceholder.typicode.com"

    @pytest.fixture(scope="class")
    def schema(self):
        """Infer schema from JSONPlaceholder."""
        from src.sampler import EndpointSampler
        from src.inferrer import SchemaInferrer

        try:
            sampler = EndpointSampler(self.BASE_URL, timeout=15, max_endpoints=10)
            responses = sampler.run()
            if not responses:
                pytest.skip("No endpoints discovered")

            inferrer = SchemaInferrer(base_url=self.BASE_URL)
            for key, response in responses.items():
                method, endpoint = key.split(" ", 1)
                inferrer.add_response(endpoint, method, response)
            return inferrer.to_dict()
        except (httpx.ConnectError, httpx.TimeoutException):
            pytest.skip("Network unavailable")

    def test_base_url_preserved(self, schema):
        assert schema["base_url"] == self.BASE_URL

    def test_users_endpoint_discovered(self, schema):
        endpoints = schema["endpoints"]
        assert any("/users" in ep for ep in endpoints)

    def test_users_has_fields(self, schema):
        endpoints = schema["endpoints"]
        users_key = next((k for k in endpoints if "/users" in k), None)
        if not users_key:
            pytest.skip("/users not discovered")

        schema_200 = endpoints[users_key]["GET"]["responses"]["200"]["schema"]
        props = schema_200.get("properties", schema_200.get("items", {}).get("properties", {}))

        assert "id" in props or "Id" in props


class TestDriftDetectionUnit:
    """Unit tests for drift detection (no network)."""

    def test_identical_schemas_score_1(self):
        from src.inferrer import compute_similarity

        schema = {
            "base_url": "https://test.com",
            "endpoints": {
                "/users": {"GET": {"responses": {"200": {"schema": {
                    "type": "object",
                    "properties": {"id": {"type": "integer"}, "name": {"type": "string"}}
                }}}}}
            },
            "version": "1.0"
        }
        assert compute_similarity(schema, schema) == 1.0

    def test_completely_different_schemas_score_0(self):
        from src.inferrer import compute_similarity

        schema_a = {
            "base_url": "",
            "endpoints": {"/foo": {"GET": {"responses": {"200": {"schema": {
                "type": "object", "properties": {"a": {"type": "integer"}}
            }}}}}},
            "version": "1.0"
        }
        schema_b = {
            "base_url": "",
            "endpoints": {"/bar": {"GET": {"responses": {"200": {"schema": {
                "type": "object", "properties": {"z": {"type": "string"}}
            }}}}}},
            "version": "1.0"
        }
        assert compute_similarity(schema_a, schema_b) == 0.0

    def test_partial_drift_score_between_0_and_1(self):
        from src.inferrer import compute_similarity

        schema1 = {
            "base_url": "",
            "endpoints": {"/users": {"GET": {"responses": {"200": {"schema": {
                "type": "object",
                "properties": {"id": {"type": "integer"}, "name": {"type": "string"}, "email": {"type": "string"}}
            }}}}}},
            "version": "1.0"
        }
        schema2 = {
            "base_url": "",
            "endpoints": {"/users": {"GET": {"responses": {"200": {"schema": {
                "type": "object",
                "properties": {"id": {"type": "integer"}, "name": {"type": "string"}, "age": {"type": "integer"}}
            }}}}}},
            "version": "1.0"
        }
        score = compute_similarity(schema1, schema2)
        assert 0.0 < score < 1.0

    def test_compute_drift_diff_detects_added_field(self):
        from src.inferrer import compute_drift_diff

        old = {
            "base_url": "",
            "endpoints": {"/users": {"GET": {"responses": {"200": {"schema": {
                "type": "object", "properties": {"id": {"type": "integer"}}
            }}}}}},
            "version": "1.0"
        }
        new = {
            "base_url": "",
            "endpoints": {"/users": {"GET": {"responses": {"200": {"schema": {
                "type": "object", "properties": {"id": {"type": "integer"}, "email": {"type": "string"}}
            }}}}}},
            "version": "1.0"
        }
        diff = compute_drift_diff(old, new)
        added_fields = [f["field"] for f in diff["added_fields"]]
        assert "email" in added_fields
        assert diff["similarity"] < 1.0

    def test_compute_drift_diff_detects_type_change(self):
        from src.inferrer import compute_drift_diff

        old = {
            "base_url": "",
            "endpoints": {"/users": {"GET": {"responses": {"200": {"schema": {
                "type": "object", "properties": {"count": {"type": "integer"}}
            }}}}}},
            "version": "1.0"
        }
        new = {
            "base_url": "",
            "endpoints": {"/users": {"GET": {"responses": {"200": {"schema": {
                "type": "object", "properties": {"count": {"type": "string"}}
            }}}}}},
            "version": "1.0"
        }
        diff = compute_drift_diff(old, new)
        assert len(diff["changed_types"]) == 1
        assert diff["changed_types"][0]["old_type"] == "integer"
        assert diff["changed_types"][0]["new_type"] == "string"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
