"""Auto-generated API client with Pydantic validation."""
import httpx
from typing import Optional, Dict, Any, Type, TypeVar
from contextlib import asynccontextmanager
from pydantic import BaseModel, ValidationError

T = TypeVar('T', bound=BaseModel)


class BeVyonicaComClient:
    """API Client for https://be.vyonica.com."""

    def __init__(self, base_url: str, api_key: Optional[str] = None):
        self.base_url = base_url
        self.api_key = api_key
        self.client = httpx.AsyncClient(base_url=base_url)

    async def close(self):
        """Close HTTP client."""
        await self.client.aclose()

    @asynccontextmanager
    async def session(self):
        """Context manager for client session."""
        try:
            yield self
        finally:
            await self.close()

    async def request(
        self,
        method: str,
        endpoint: str,
        response_model: Optional[Type[T]] = None,
        **kwargs
    ) -> Any:
        """Make HTTP request with optional validation."""
        headers = {}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        resp = await self.client.request(method, endpoint, headers=headers, **kwargs)
        resp.raise_for_status()

        data = resp.json() if resp.text else {}

        if response_model:
            try:
                return response_model(**data)
            except ValidationError as e:
                raise ValueError(f"Response validation failed: {e}")

        return data


    async def health(self) -> Dict[str, Any]:
        """/health endpoint."""
        return await self.request("GET", "/health")


    async def api_v1_auth_register_actor(self) -> Dict[str, Any]:
        """/api/v1/auth/register/actor endpoint."""
        return await self.request("GET", "/api/v1/auth/register/actor")


    async def api_v1_auth_register_superadmin(self) -> Dict[str, Any]:
        """/api/v1/auth/register/superadmin endpoint."""
        return await self.request("GET", "/api/v1/auth/register/superadmin")


    async def api_v1_auth_register_customer(self) -> Dict[str, Any]:
        """/api/v1/auth/register/customer endpoint."""
        return await self.request("GET", "/api/v1/auth/register/customer")


    async def api_v1_auth_login(self) -> Dict[str, Any]:
        """/api/v1/auth/login endpoint."""
        return await self.request("GET", "/api/v1/auth/login")


    async def api_v1_auth_forgot_password(self) -> Dict[str, Any]:
        """/api/v1/auth/forgot-password endpoint."""
        return await self.request("GET", "/api/v1/auth/forgot-password")


    async def api_v1_auth_reset_password(self) -> Dict[str, Any]:
        """/api/v1/auth/reset-password endpoint."""
        return await self.request("GET", "/api/v1/auth/reset-password")


    async def api_v1_auth_force_change_password(self) -> Dict[str, Any]:
        """/api/v1/auth/force-change-password endpoint."""
        return await self.request("GET", "/api/v1/auth/force-change-password")


    async def api_v1_auth_verify_email(self) -> Dict[str, Any]:
        """/api/v1/auth/verify-email endpoint."""
        return await self.request("GET", "/api/v1/auth/verify-email")


    async def api_v1_auth_refresh(self) -> Dict[str, Any]:
        """/api/v1/auth/refresh endpoint."""
        return await self.request("GET", "/api/v1/auth/refresh")


    async def api_v1_profile_me(self) -> Dict[str, Any]:
        """/api/v1/profile/me endpoint."""
        return await self.request("GET", "/api/v1/profile/me")


    async def api_v1_profile_change_password(self) -> Dict[str, Any]:
        """/api/v1/profile/change-password endpoint."""
        return await self.request("GET", "/api/v1/profile/change-password")


    async def api_v1_profile_avatar(self) -> Dict[str, Any]:
        """/api/v1/profile/avatar endpoint."""
        return await self.request("GET", "/api/v1/profile/avatar")


    async def api_v1_profile_avatar__user_id(self) -> Dict[str, Any]:
        """/api/v1/profile/avatar/{user_id} endpoint."""
        return await self.request("GET", "/api/v1/profile/avatar/{user_id}")


    async def api_v1_agency_register(self) -> Dict[str, Any]:
        """/api/v1/agency/register endpoint."""
        return await self.request("GET", "/api/v1/agency/register")


    async def api_v1_agency__studio_id(self) -> Dict[str, Any]:
        """/api/v1/agency/{studio_id} endpoint."""
        return await self.request("GET", "/api/v1/agency/{studio_id}")


    async def api_v1_agency_staff(self) -> Dict[str, Any]:
        """/api/v1/agency/staff endpoint."""
        return await self.request("GET", "/api/v1/agency/staff")


    async def api_v1_agency_staff__member_id(self) -> Dict[str, Any]:
        """/api/v1/agency/staff/{member_id} endpoint."""
        return await self.request("GET", "/api/v1/agency/staff/{member_id}")


    async def api_v1_agency_staff__member_id_deactivate(self) -> Dict[str, Any]:
        """/api/v1/agency/staff/{member_id}/deactivate endpoint."""
        return await self.request("GET", "/api/v1/agency/staff/{member_id}/deactivate")


    async def api_v1_agency_staff__member_id_activate(self) -> Dict[str, Any]:
        """/api/v1/agency/staff/{member_id}/activate endpoint."""
        return await self.request("GET", "/api/v1/agency/staff/{member_id}/activate")


    async def api_v1_agency_staff__member_id_role(self) -> Dict[str, Any]:
        """/api/v1/agency/staff/{member_id}/role endpoint."""
        return await self.request("GET", "/api/v1/agency/staff/{member_id}/role")


    async def api_v1_agency_invitations(self) -> Dict[str, Any]:
        """/api/v1/agency/invitations endpoint."""
        return await self.request("GET", "/api/v1/agency/invitations")


    async def api_v1_agency_invitations__invitation_id_resend(self) -> Dict[str, Any]:
        """/api/v1/agency/invitations/{invitation_id}/resend endpoint."""
        return await self.request("GET", "/api/v1/agency/invitations/{invitation_id}/resend")


    async def api_v1_agency_invitations__invitation_id(self) -> Dict[str, Any]:
        """/api/v1/agency/invitations/{invitation_id} endpoint."""
        return await self.request("GET", "/api/v1/agency/invitations/{invitation_id}")


    async def api_v1_subscriptions_packages(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/packages endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/packages")


    async def api_v1_subscriptions_packages__package_id(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/packages/{package_id} endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/packages/{package_id}")


    async def api_v1_subscriptions_packages_all_admin(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/packages/all/admin endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/packages/all/admin")


    async def api_v1_subscriptions_packages__package_id_activate(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/packages/{package_id}/activate endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/packages/{package_id}/activate")


    async def api_v1_subscriptions_packages__package_id_deactivate(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/packages/{package_id}/deactivate endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/packages/{package_id}/deactivate")


    async def api_v1_subscriptions_studio_upgrade(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/upgrade endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/upgrade")


    async def api_v1_subscriptions_studio_downgrade(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/downgrade endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/downgrade")


    async def api_v1_subscriptions_studio_downgrade_cancel(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/downgrade/cancel endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/downgrade/cancel")


    async def api_v1_subscriptions_studio_cancel(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/cancel endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/cancel")


    async def api_v1_subscriptions_studio_history(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/history endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/history")


    async def api_v1_subscriptions_studio_current(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/current endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/current")


    async def api_v1_subscriptions_studio_portal(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio/portal endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio/portal")


    async def api_v1_subscriptions_studio(self) -> Dict[str, Any]:
        """/api/v1/subscriptions/studio endpoint."""
        return await self.request("GET", "/api/v1/subscriptions/studio")


    async def api_v1_notifications(self) -> Dict[str, Any]:
        """/api/v1/notifications endpoint."""
        return await self.request("GET", "/api/v1/notifications")


    async def api_v1_notifications_unread_count(self) -> Dict[str, Any]:
        """/api/v1/notifications/unread-count endpoint."""
        return await self.request("GET", "/api/v1/notifications/unread-count")


    async def api_v1_notifications__notification_id_read(self) -> Dict[str, Any]:
        """/api/v1/notifications/{notification_id}/read endpoint."""
        return await self.request("GET", "/api/v1/notifications/{notification_id}/read")


    async def api_v1_notifications_read_all(self) -> Dict[str, Any]:
        """/api/v1/notifications/read-all endpoint."""
        return await self.request("GET", "/api/v1/notifications/read-all")


    async def api_v1_notifications__notification_id(self) -> Dict[str, Any]:
        """/api/v1/notifications/{notification_id} endpoint."""
        return await self.request("GET", "/api/v1/notifications/{notification_id}")


    async def api_v1_notifications_stream(self) -> Dict[str, Any]:
        """/api/v1/notifications/stream endpoint."""
        return await self.request("GET", "/api/v1/notifications/stream")


    async def api_v1_notifications_test_trigger(self) -> Dict[str, Any]:
        """/api/v1/notifications/test/trigger endpoint."""
        return await self.request("GET", "/api/v1/notifications/test/trigger")


    async def api_v1_projects(self) -> Dict[str, Any]:
        """/api/v1/projects endpoint."""
        return await self.request("GET", "/api/v1/projects")


    async def api_v1_projects__project_id(self) -> Dict[str, Any]:
        """/api/v1/projects/{project_id} endpoint."""
        return await self.request("GET", "/api/v1/projects/{project_id}")


    async def api_v1_projects__project_id_invite_actor(self) -> Dict[str, Any]:
        """/api/v1/projects/{project_id}/invite-actor endpoint."""
        return await self.request("GET", "/api/v1/projects/{project_id}/invite-actor")


    async def api_v1_projects_invitations__invitation_id_accept(self) -> Dict[str, Any]:
        """/api/v1/projects/invitations/{invitation_id}/accept endpoint."""
        return await self.request("GET", "/api/v1/projects/invitations/{invitation_id}/accept")


    async def api_v1_projects_invitations__invitation_id_reject(self) -> Dict[str, Any]:
        """/api/v1/projects/invitations/{invitation_id}/reject endpoint."""
        return await self.request("GET", "/api/v1/projects/invitations/{invitation_id}/reject")


    async def api_v1_projects__project_id_actors(self) -> Dict[str, Any]:
        """/api/v1/projects/{project_id}/actors endpoint."""
        return await self.request("GET", "/api/v1/projects/{project_id}/actors")


    async def api_v1_projects_invitations_my_invitations(self) -> Dict[str, Any]:
        """/api/v1/projects/invitations/my-invitations endpoint."""
        return await self.request("GET", "/api/v1/projects/invitations/my-invitations")


    async def api_v1_projects__project_id_consent_request(self) -> Dict[str, Any]:
        """/api/v1/projects/{project_id}/consent-request endpoint."""
        return await self.request("GET", "/api/v1/projects/{project_id}/consent-request")


    async def api_v1_projects__project_id_consents(self) -> Dict[str, Any]:
        """/api/v1/projects/{project_id}/consents endpoint."""
        return await self.request("GET", "/api/v1/projects/{project_id}/consents")


    async def api_v1_projects_consents__consent_id_approve(self) -> Dict[str, Any]:
        """/api/v1/projects/consents/{consent_id}/approve endpoint."""
        return await self.request("GET", "/api/v1/projects/consents/{consent_id}/approve")


    async def api_v1_projects_consents__consent_id_reject(self) -> Dict[str, Any]:
        """/api/v1/projects/consents/{consent_id}/reject endpoint."""
        return await self.request("GET", "/api/v1/projects/consents/{consent_id}/reject")


    async def api_v1_contracts_voice_rights_upload(self) -> Dict[str, Any]:
        """/api/v1/contracts/voice-rights/upload endpoint."""
        return await self.request("GET", "/api/v1/contracts/voice-rights/upload")


    async def api_v1_contracts_nda_upload(self) -> Dict[str, Any]:
        """/api/v1/contracts/nda/upload endpoint."""
        return await self.request("GET", "/api/v1/contracts/nda/upload")


    async def api_v1_actors_search(self) -> Dict[str, Any]:
        """/api/v1/actors/search endpoint."""
        return await self.request("GET", "/api/v1/actors/search")


    async def api_v1_webhooks_stripe(self) -> Dict[str, Any]:
        """/api/v1/webhooks/stripe endpoint."""
        return await self.request("GET", "/api/v1/webhooks/stripe")


    async def api_v1_payments_projects(self) -> Dict[str, Any]:
        """/api/v1/payments/projects endpoint."""
        return await self.request("GET", "/api/v1/payments/projects")


    async def api_v1_payments_projects__payment_id(self) -> Dict[str, Any]:
        """/api/v1/payments/projects/{payment_id} endpoint."""
        return await self.request("GET", "/api/v1/payments/projects/{payment_id}")


    async def api_v1_payments_projects_by_project__project_id(self) -> Dict[str, Any]:
        """/api/v1/payments/projects/by-project/{project_id} endpoint."""
        return await self.request("GET", "/api/v1/payments/projects/by-project/{project_id}")


    async def api_v1_payments_fee_breakdown(self) -> Dict[str, Any]:
        """/api/v1/payments/fee-breakdown endpoint."""
        return await self.request("GET", "/api/v1/payments/fee-breakdown")


    async def api_v1_payments_payouts(self) -> Dict[str, Any]:
        """/api/v1/payments/payouts endpoint."""
        return await self.request("GET", "/api/v1/payments/payouts")


    async def api_v1_payments_payouts_execute(self) -> Dict[str, Any]:
        """/api/v1/payments/payouts/execute endpoint."""
        return await self.request("GET", "/api/v1/payments/payouts/execute")


    async def api_v1_payments_payouts__payout_id(self) -> Dict[str, Any]:
        """/api/v1/payments/payouts/{payout_id} endpoint."""
        return await self.request("GET", "/api/v1/payments/payouts/{payout_id}")


    async def api_v1_payments_payouts_pending_list(self) -> Dict[str, Any]:
        """/api/v1/payments/payouts/pending/list endpoint."""
        return await self.request("GET", "/api/v1/payments/payouts/pending/list")


    async def api_v1_customer_subscription(self) -> Dict[str, Any]:
        """/api/v1/customer/subscription endpoint."""
        return await self.request("GET", "/api/v1/customer/subscription")


    async def api_v1_customer_subscription_history(self) -> Dict[str, Any]:
        """/api/v1/customer/subscription/history endpoint."""
        return await self.request("GET", "/api/v1/customer/subscription/history")


    async def api_v1_customer_subscription_status(self) -> Dict[str, Any]:
        """/api/v1/customer/subscription/status endpoint."""
        return await self.request("GET", "/api/v1/customer/subscription/status")


    async def api_v1_customer_subscription_portal(self) -> Dict[str, Any]:
        """/api/v1/customer/subscription/portal endpoint."""
        return await self.request("GET", "/api/v1/customer/subscription/portal")


    async def api_v1_voice_cloning_clone(self) -> Dict[str, Any]:
        """/api/v1/voice-cloning/clone endpoint."""
        return await self.request("GET", "/api/v1/voice-cloning/clone")


    async def api_v1_voice_cloning_quota(self) -> Dict[str, Any]:
        """/api/v1/voice-cloning/quota endpoint."""
        return await self.request("GET", "/api/v1/voice-cloning/quota")


    async def api_v1_voice_cloning_jobs(self) -> Dict[str, Any]:
        """/api/v1/voice-cloning/jobs endpoint."""
        return await self.request("GET", "/api/v1/voice-cloning/jobs")


    async def api_v1_voice_cloning_jobs__job_id(self) -> Dict[str, Any]:
        """/api/v1/voice-cloning/jobs/{job_id} endpoint."""
        return await self.request("GET", "/api/v1/voice-cloning/jobs/{job_id}")


    async def api_v1_voice_cloning_jobs__job_id_download(self) -> Dict[str, Any]:
        """/api/v1/voice-cloning/jobs/{job_id}/download endpoint."""
        return await self.request("GET", "/api/v1/voice-cloning/jobs/{job_id}/download")


    async def api_v1_voice_cloning_jobs__job_id_regenerate(self) -> Dict[str, Any]:
        """/api/v1/voice-cloning/jobs/{job_id}/regenerate endpoint."""
        return await self.request("GET", "/api/v1/voice-cloning/jobs/{job_id}/regenerate")


    async def api_v1_user_voices_upload(self) -> Dict[str, Any]:
        """/api/v1/user-voices/upload endpoint."""
        return await self.request("GET", "/api/v1/user-voices/upload")


    async def api_v1_user_voices_save_from_job__job_id(self) -> Dict[str, Any]:
        """/api/v1/user-voices/save-from-job/{job_id} endpoint."""
        return await self.request("GET", "/api/v1/user-voices/save-from-job/{job_id}")


    async def api_v1_user_voices(self) -> Dict[str, Any]:
        """/api/v1/user-voices endpoint."""
        return await self.request("GET", "/api/v1/user-voices")


    async def api_v1_user_voices__voice_id(self) -> Dict[str, Any]:
        """/api/v1/user-voices/{voice_id} endpoint."""
        return await self.request("GET", "/api/v1/user-voices/{voice_id}")


    async def api_v1_user_voices__voice_id_download(self) -> Dict[str, Any]:
        """/api/v1/user-voices/{voice_id}/download endpoint."""
        return await self.request("GET", "/api/v1/user-voices/{voice_id}/download")


    async def api_v1_dev_preprocess(self) -> Dict[str, Any]:
        """/api/v1/dev/preprocess endpoint."""
        return await self.request("GET", "/api/v1/dev/preprocess")


    async def api_v1_dev_voice_clone_create(self) -> Dict[str, Any]:
        """/api/v1/dev/voice-clone/create endpoint."""
        return await self.request("GET", "/api/v1/dev/voice-clone/create")


    async def api_v1_dev_voice_clone_status__job_id(self) -> Dict[str, Any]:
        """/api/v1/dev/voice-clone/status/{job_id} endpoint."""
        return await self.request("GET", "/api/v1/dev/voice-clone/status/{job_id}")


    async def api_v1_dev_voice_clone_result__job_id(self) -> Dict[str, Any]:
        """/api/v1/dev/voice-clone/result/{job_id} endpoint."""
        return await self.request("GET", "/api/v1/dev/voice-clone/result/{job_id}")


    async def api_v1_dev_status(self) -> Dict[str, Any]:
        """/api/v1/dev/status endpoint."""
        return await self.request("GET", "/api/v1/dev/status")


    async def api_v1_voice_creator_languages(self) -> Dict[str, Any]:
        """/api/v1/voice-creator/languages endpoint."""
        return await self.request("GET", "/api/v1/voice-creator/languages")


    async def api_v1_voice_creator_voices(self) -> Dict[str, Any]:
        """/api/v1/voice-creator/voices endpoint."""
        return await self.request("GET", "/api/v1/voice-creator/voices")


    async def api_v1_voice_creator_voices__voice_id_promo(self) -> Dict[str, Any]:
        """/api/v1/voice-creator/voices/{voice_id}/promo endpoint."""
        return await self.request("GET", "/api/v1/voice-creator/voices/{voice_id}/promo")


    async def api_v1_voice_creator_synthesize(self) -> Dict[str, Any]:
        """/api/v1/voice-creator/synthesize endpoint."""
        return await self.request("GET", "/api/v1/voice-creator/synthesize")


    async def api_v1_voice_creator_health(self) -> Dict[str, Any]:
        """/api/v1/voice-creator/health endpoint."""
        return await self.request("GET", "/api/v1/voice-creator/health")


    async def api_v1_dubber_analyze(self) -> Dict[str, Any]:
        """/api/v1/dubber/analyze endpoint."""
        return await self.request("GET", "/api/v1/dubber/analyze")


    async def api_v1_dubber_analyze__analyze_id(self) -> Dict[str, Any]:
        """/api/v1/dubber/analyze/{analyze_id} endpoint."""
        return await self.request("GET", "/api/v1/dubber/analyze/{analyze_id}")


    async def api_v1_dubber_analyze__analyze_id_speakers__label_sample(self) -> Dict[str, Any]:
        """/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample endpoint."""
        return await self.request("GET", "/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample")


    async def api_v1_dubber_analyze__analyze_id_translate(self) -> Dict[str, Any]:
        """/api/v1/dubber/analyze/{analyze_id}/translate endpoint."""
        return await self.request("GET", "/api/v1/dubber/analyze/{analyze_id}/translate")


    async def api_v1_dubber_translate__translate_id(self) -> Dict[str, Any]:
        """/api/v1/dubber/translate/{translate_id} endpoint."""
        return await self.request("GET", "/api/v1/dubber/translate/{translate_id}")


    async def api_v1_dubber_jobs(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs")


    async def api_v1_dubber_jobs__job_id(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id} endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}")


    async def api_v1_dubber_jobs__job_id_result(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/result endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/result")


    async def api_v1_dubber_jobs__job_id_original(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/original endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/original")


    async def api_v1_dubber_jobs__job_id_segments(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/segments endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/segments")


    async def api_v1_dubber_jobs__job_id_segments__index_audio(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/segments/{index}/audio endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/segments/{index}/audio")


    async def api_v1_dubber_jobs__job_id_segments__index_regenerate(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate")


    async def api_v1_dubber_jobs__job_id_waveform(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/waveform endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/waveform")


    async def api_v1_dubber_jobs__job_id_studio_export(self) -> Dict[str, Any]:
        """/api/v1/dubber/jobs/{job_id}/studio-export endpoint."""
        return await self.request("GET", "/api/v1/dubber/jobs/{job_id}/studio-export")


    async def api_v1_dubber_subtitle_create(self) -> Dict[str, Any]:
        """/api/v1/dubber/subtitle/create endpoint."""
        return await self.request("GET", "/api/v1/dubber/subtitle/create")


    async def api_v1_dubber_subtitle__job_id(self) -> Dict[str, Any]:
        """/api/v1/dubber/subtitle/{job_id} endpoint."""
        return await self.request("GET", "/api/v1/dubber/subtitle/{job_id}")


    async def api_v1_dubber_subtitle__job_id_srt(self) -> Dict[str, Any]:
        """/api/v1/dubber/subtitle/{job_id}/srt endpoint."""
        return await self.request("GET", "/api/v1/dubber/subtitle/{job_id}/srt")


    async def api_v1_dubber_subtitle__job_id_vtt(self) -> Dict[str, Any]:
        """/api/v1/dubber/subtitle/{job_id}/vtt endpoint."""
        return await self.request("GET", "/api/v1/dubber/subtitle/{job_id}/vtt")


    async def api_v1_dubber_subtitle__job_id_video(self) -> Dict[str, Any]:
        """/api/v1/dubber/subtitle/{job_id}/video endpoint."""
        return await self.request("GET", "/api/v1/dubber/subtitle/{job_id}/video")


    async def api_v1_chatbot_sessions(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions")


    async def api_v1_chatbot_sessions__session_id(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions/{session_id} endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions/{session_id}")


    async def api_v1_chatbot_sessions__session_id_media(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions/{session_id}/media endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions/{session_id}/media")


    async def api_v1_chatbot_sessions__session_id_media__media_id(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions/{session_id}/media/{media_id} endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions/{session_id}/media/{media_id}")


    async def api_v1_chatbot_sessions__session_id_preview(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions/{session_id}/preview endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions/{session_id}/preview")


    async def api_v1_chatbot_sessions__session_id_cancel(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions/{session_id}/cancel endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions/{session_id}/cancel")


    async def api_v1_chatbot_sessions__session_id_clear(self) -> Dict[str, Any]:
        """/api/v1/chatbot/sessions/{session_id}/clear endpoint."""
        return await self.request("GET", "/api/v1/chatbot/sessions/{session_id}/clear")


    async def api_v1_chatbot_meta_tts(self) -> Dict[str, Any]:
        """/api/v1/chatbot/meta/tts endpoint."""
        return await self.request("GET", "/api/v1/chatbot/meta/tts")


    async def api_v1_chatbot_meta_ai_transition(self) -> Dict[str, Any]:
        """/api/v1/chatbot/meta/ai_transition endpoint."""
        return await self.request("GET", "/api/v1/chatbot/meta/ai_transition")


    async def api_v1_customer_marketplace_listings(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/listings endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/listings")


    async def api_v1_customer_marketplace_listings_mine(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/listings/mine endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/listings/mine")


    async def api_v1_customer_marketplace_listings__listing_id(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/listings/{listing_id} endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/listings/{listing_id}")


    async def api_v1_customer_marketplace_listings__listing_id_preview_audio(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/listings/{listing_id}/preview-audio endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/listings/{listing_id}/preview-audio")


    async def api_v1_customer_marketplace_offers(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/offers endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/offers")


    async def api_v1_customer_marketplace_offers_incoming(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/offers/incoming endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/offers/incoming")


    async def api_v1_customer_marketplace_offers_sent(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/offers/sent endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/offers/sent")


    async def api_v1_customer_marketplace_offers__offer_id_respond(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/offers/{offer_id}/respond endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/offers/{offer_id}/respond")


    async def api_v1_customer_marketplace_consents__offer_id_sign(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/consents/{offer_id}/sign endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/consents/{offer_id}/sign")


    async def api_v1_customer_marketplace_consents_offer__offer_id(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/consents/offer/{offer_id} endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/consents/offer/{offer_id}")


    async def api_v1_customer_marketplace_consents__consent_id_pdf(self) -> Dict[str, Any]:
        """/api/v1/customer/marketplace/consents/{consent_id}/pdf endpoint."""
        return await self.request("GET", "/api/v1/customer/marketplace/consents/{consent_id}/pdf")


    async def api_v1_lead_submit(self) -> Dict[str, Any]:
        """/api/v1/lead/submit endpoint."""
        return await self.request("GET", "/api/v1/lead/submit")


    async def api_sdk_v1_voice_cloning_clone(self) -> Dict[str, Any]:
        """/api/sdk/v1/voice-cloning/clone endpoint."""
        return await self.request("GET", "/api/sdk/v1/voice-cloning/clone")


    async def api_sdk_v1_voice_cloning_jobs__job_id(self) -> Dict[str, Any]:
        """/api/sdk/v1/voice-cloning/jobs/{job_id} endpoint."""
        return await self.request("GET", "/api/sdk/v1/voice-cloning/jobs/{job_id}")


    async def api_sdk_v1_voice_cloning_jobs__job_id_download(self) -> Dict[str, Any]:
        """/api/sdk/v1/voice-cloning/jobs/{job_id}/download endpoint."""
        return await self.request("GET", "/api/sdk/v1/voice-cloning/jobs/{job_id}/download")


    async def api_sdk_v1_voice_cloning_usage(self) -> Dict[str, Any]:
        """/api/sdk/v1/voice-cloning/usage endpoint."""
        return await self.request("GET", "/api/sdk/v1/voice-cloning/usage")

