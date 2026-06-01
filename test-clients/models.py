"""Auto-generated Pydantic models."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime



# Models for /health



class HealthResponse(BaseModel):
    """Response model for GET /health."""

    status: str


    class Config:
        from_attributes = True




# Models for /api/v1/auth/register/actor



class ApiV1AuthRegisterActorResponse(BaseModel):
    """Response model for POST /api/v1/auth/register/actor."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/register/superadmin



class ApiV1AuthRegisterSuperadminResponse(BaseModel):
    """Response model for POST /api/v1/auth/register/superadmin."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/register/customer



class ApiV1AuthRegisterCustomerResponse(BaseModel):
    """Response model for POST /api/v1/auth/register/customer."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/login



class ApiV1AuthLoginResponse(BaseModel):
    """Response model for POST /api/v1/auth/login."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/forgot-password



class ApiV1AuthForgotPasswordResponse(BaseModel):
    """Response model for POST /api/v1/auth/forgot-password."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/reset-password



class ApiV1AuthResetPasswordResponse(BaseModel):
    """Response model for POST /api/v1/auth/reset-password."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/force-change-password



class ApiV1AuthForceChangePasswordResponse(BaseModel):
    """Response model for POST /api/v1/auth/force-change-password."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/verify-email



class ApiV1AuthVerifyEmailResponse(BaseModel):
    """Response model for POST /api/v1/auth/verify-email."""


    class Config:
        from_attributes = True




# Models for /api/v1/auth/refresh



class ApiV1AuthRefreshResponse(BaseModel):
    """Response model for POST /api/v1/auth/refresh."""


    class Config:
        from_attributes = True




# Models for /api/v1/profile/me



class ApiV1ProfileMeResponse(BaseModel):
    """Response model for GET /api/v1/profile/me."""


    class Config:
        from_attributes = True





class ApiV1ProfileMeResponse(BaseModel):
    """Response model for PATCH /api/v1/profile/me."""


    class Config:
        from_attributes = True




# Models for /api/v1/profile/change-password



class ApiV1ProfileChangePasswordResponse(BaseModel):
    """Response model for POST /api/v1/profile/change-password."""


    class Config:
        from_attributes = True




# Models for /api/v1/profile/avatar



class ApiV1ProfileAvatarResponse(BaseModel):
    """Response model for POST /api/v1/profile/avatar."""


    class Config:
        from_attributes = True




# Models for /api/v1/profile/avatar/{user_id}



class ApiV1ProfileAvatar{userId}Response(BaseModel):
    """Response model for GET /api/v1/profile/avatar/{user_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/register



class ApiV1AgencyRegisterResponse(BaseModel):
    """Response model for POST /api/v1/agency/register."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/{studio_id}



class ApiV1Agency{studioId}Response(BaseModel):
    """Response model for DELETE /api/v1/agency/{studio_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/staff



class ApiV1AgencyStaffResponse(BaseModel):
    """Response model for GET /api/v1/agency/staff."""


    class Config:
        from_attributes = True





class ApiV1AgencyStaffResponse(BaseModel):
    """Response model for POST /api/v1/agency/staff."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/staff/{member_id}



class ApiV1AgencyStaff{memberId}Response(BaseModel):
    """Response model for DELETE /api/v1/agency/staff/{member_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/staff/{member_id}/deactivate



class ApiV1AgencyStaff{memberId}DeactivateResponse(BaseModel):
    """Response model for PATCH /api/v1/agency/staff/{member_id}/deactivate."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/staff/{member_id}/activate



class ApiV1AgencyStaff{memberId}ActivateResponse(BaseModel):
    """Response model for PATCH /api/v1/agency/staff/{member_id}/activate."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/staff/{member_id}/role



class ApiV1AgencyStaff{memberId}RoleResponse(BaseModel):
    """Response model for PATCH /api/v1/agency/staff/{member_id}/role."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/invitations



class ApiV1AgencyInvitationsResponse(BaseModel):
    """Response model for GET /api/v1/agency/invitations."""


    class Config:
        from_attributes = True





class ApiV1AgencyInvitationsResponse(BaseModel):
    """Response model for POST /api/v1/agency/invitations."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/invitations/{invitation_id}/resend



class ApiV1AgencyInvitations{invitationId}ResendResponse(BaseModel):
    """Response model for POST /api/v1/agency/invitations/{invitation_id}/resend."""


    class Config:
        from_attributes = True




# Models for /api/v1/agency/invitations/{invitation_id}



class ApiV1AgencyInvitations{invitationId}Response(BaseModel):
    """Response model for DELETE /api/v1/agency/invitations/{invitation_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/packages



class ApiV1SubscriptionsPackagesResponse(BaseModel):
    """Response model for GET /api/v1/subscriptions/packages."""


    class Config:
        from_attributes = True





class ApiV1SubscriptionsPackagesResponse(BaseModel):
    """Response model for POST /api/v1/subscriptions/packages."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/packages/{package_id}



class ApiV1SubscriptionsPackages{packageId}Response(BaseModel):
    """Response model for GET /api/v1/subscriptions/packages/{package_id}."""


    class Config:
        from_attributes = True





class ApiV1SubscriptionsPackages{packageId}Response(BaseModel):
    """Response model for PATCH /api/v1/subscriptions/packages/{package_id}."""


    class Config:
        from_attributes = True





class ApiV1SubscriptionsPackages{packageId}Response(BaseModel):
    """Response model for DELETE /api/v1/subscriptions/packages/{package_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/packages/all/admin



class ApiV1SubscriptionsPackagesAllAdminResponse(BaseModel):
    """Response model for GET /api/v1/subscriptions/packages/all/admin."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/packages/{package_id}/activate



class ApiV1SubscriptionsPackages{packageId}ActivateResponse(BaseModel):
    """Response model for PATCH /api/v1/subscriptions/packages/{package_id}/activate."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/packages/{package_id}/deactivate



class ApiV1SubscriptionsPackages{packageId}DeactivateResponse(BaseModel):
    """Response model for PATCH /api/v1/subscriptions/packages/{package_id}/deactivate."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/upgrade



class ApiV1SubscriptionsStudioUpgradeResponse(BaseModel):
    """Response model for POST /api/v1/subscriptions/studio/upgrade."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/downgrade



class ApiV1SubscriptionsStudioDowngradeResponse(BaseModel):
    """Response model for POST /api/v1/subscriptions/studio/downgrade."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/downgrade/cancel



class ApiV1SubscriptionsStudioDowngradeCancelResponse(BaseModel):
    """Response model for DELETE /api/v1/subscriptions/studio/downgrade/cancel."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/cancel



class ApiV1SubscriptionsStudioCancelResponse(BaseModel):
    """Response model for POST /api/v1/subscriptions/studio/cancel."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/history



class ApiV1SubscriptionsStudioHistoryResponse(BaseModel):
    """Response model for GET /api/v1/subscriptions/studio/history."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/current



class ApiV1SubscriptionsStudioCurrentResponse(BaseModel):
    """Response model for GET /api/v1/subscriptions/studio/current."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio/portal



class ApiV1SubscriptionsStudioPortalResponse(BaseModel):
    """Response model for POST /api/v1/subscriptions/studio/portal."""


    class Config:
        from_attributes = True




# Models for /api/v1/subscriptions/studio



class ApiV1SubscriptionsStudioResponse(BaseModel):
    """Response model for POST /api/v1/subscriptions/studio."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications



class ApiV1NotificationsResponse(BaseModel):
    """Response model for GET /api/v1/notifications."""


    class Config:
        from_attributes = True





class ApiV1NotificationsResponse(BaseModel):
    """Response model for DELETE /api/v1/notifications."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications/unread-count



class ApiV1NotificationsUnreadCountResponse(BaseModel):
    """Response model for GET /api/v1/notifications/unread-count."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications/{notification_id}/read



class ApiV1Notifications{notificationId}ReadResponse(BaseModel):
    """Response model for PATCH /api/v1/notifications/{notification_id}/read."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications/read-all



class ApiV1NotificationsReadAllResponse(BaseModel):
    """Response model for PATCH /api/v1/notifications/read-all."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications/{notification_id}



class ApiV1Notifications{notificationId}Response(BaseModel):
    """Response model for DELETE /api/v1/notifications/{notification_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications/stream



class ApiV1NotificationsStreamResponse(BaseModel):
    """Response model for GET /api/v1/notifications/stream."""


    class Config:
        from_attributes = True




# Models for /api/v1/notifications/test/trigger



class ApiV1NotificationsTestTriggerResponse(BaseModel):
    """Response model for POST /api/v1/notifications/test/trigger."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects



class ApiV1ProjectsResponse(BaseModel):
    """Response model for POST /api/v1/projects."""


    class Config:
        from_attributes = True





class ApiV1ProjectsResponse(BaseModel):
    """Response model for GET /api/v1/projects."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/{project_id}



class ApiV1Projects{projectId}Response(BaseModel):
    """Response model for GET /api/v1/projects/{project_id}."""


    class Config:
        from_attributes = True





class ApiV1Projects{projectId}Response(BaseModel):
    """Response model for PATCH /api/v1/projects/{project_id}."""


    class Config:
        from_attributes = True





class ApiV1Projects{projectId}Response(BaseModel):
    """Response model for DELETE /api/v1/projects/{project_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/{project_id}/invite-actor



class ApiV1Projects{projectId}InviteActorResponse(BaseModel):
    """Response model for POST /api/v1/projects/{project_id}/invite-actor."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/invitations/{invitation_id}/accept



class ApiV1ProjectsInvitations{invitationId}AcceptResponse(BaseModel):
    """Response model for POST /api/v1/projects/invitations/{invitation_id}/accept."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/invitations/{invitation_id}/reject



class ApiV1ProjectsInvitations{invitationId}RejectResponse(BaseModel):
    """Response model for POST /api/v1/projects/invitations/{invitation_id}/reject."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/{project_id}/actors



class ApiV1Projects{projectId}ActorsResponse(BaseModel):
    """Response model for GET /api/v1/projects/{project_id}/actors."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/invitations/my-invitations



class ApiV1ProjectsInvitationsMyInvitationsResponse(BaseModel):
    """Response model for GET /api/v1/projects/invitations/my-invitations."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/{project_id}/consent-request



class ApiV1Projects{projectId}ConsentRequestResponse(BaseModel):
    """Response model for POST /api/v1/projects/{project_id}/consent-request."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/{project_id}/consents



class ApiV1Projects{projectId}ConsentsResponse(BaseModel):
    """Response model for GET /api/v1/projects/{project_id}/consents."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/consents/{consent_id}/approve



class ApiV1ProjectsConsents{consentId}ApproveResponse(BaseModel):
    """Response model for POST /api/v1/projects/consents/{consent_id}/approve."""


    class Config:
        from_attributes = True




# Models for /api/v1/projects/consents/{consent_id}/reject



class ApiV1ProjectsConsents{consentId}RejectResponse(BaseModel):
    """Response model for POST /api/v1/projects/consents/{consent_id}/reject."""


    class Config:
        from_attributes = True




# Models for /api/v1/contracts/voice-rights/upload



class ApiV1ContractsVoiceRightsUploadResponse(BaseModel):
    """Response model for POST /api/v1/contracts/voice-rights/upload."""


    class Config:
        from_attributes = True




# Models for /api/v1/contracts/nda/upload



class ApiV1ContractsNdaUploadResponse(BaseModel):
    """Response model for POST /api/v1/contracts/nda/upload."""


    class Config:
        from_attributes = True




# Models for /api/v1/actors/search



class ApiV1ActorsSearchResponse(BaseModel):
    """Response model for GET /api/v1/actors/search."""


    class Config:
        from_attributes = True




# Models for /api/v1/webhooks/stripe



class ApiV1WebhooksStripeResponse(BaseModel):
    """Response model for POST /api/v1/webhooks/stripe."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/projects



class ApiV1PaymentsProjectsResponse(BaseModel):
    """Response model for POST /api/v1/payments/projects."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/projects/{payment_id}



class ApiV1PaymentsProjects{paymentId}Response(BaseModel):
    """Response model for GET /api/v1/payments/projects/{payment_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/projects/by-project/{project_id}



class ApiV1PaymentsProjectsByProject{projectId}Response(BaseModel):
    """Response model for GET /api/v1/payments/projects/by-project/{project_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/fee-breakdown



class ApiV1PaymentsFeeBreakdownResponse(BaseModel):
    """Response model for GET /api/v1/payments/fee-breakdown."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/payouts



class ApiV1PaymentsPayoutsResponse(BaseModel):
    """Response model for POST /api/v1/payments/payouts."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/payouts/execute



class ApiV1PaymentsPayoutsExecuteResponse(BaseModel):
    """Response model for POST /api/v1/payments/payouts/execute."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/payouts/{payout_id}



class ApiV1PaymentsPayouts{payoutId}Response(BaseModel):
    """Response model for GET /api/v1/payments/payouts/{payout_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/payments/payouts/pending/list



class ApiV1PaymentsPayoutsPendingListResponse(BaseModel):
    """Response model for GET /api/v1/payments/payouts/pending/list."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/subscription



class ApiV1CustomerSubscriptionResponse(BaseModel):
    """Response model for GET /api/v1/customer/subscription."""


    class Config:
        from_attributes = True





class ApiV1CustomerSubscriptionResponse(BaseModel):
    """Response model for POST /api/v1/customer/subscription."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/subscription/history



class ApiV1CustomerSubscriptionHistoryResponse(BaseModel):
    """Response model for GET /api/v1/customer/subscription/history."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/subscription/status



class ApiV1CustomerSubscriptionStatusResponse(BaseModel):
    """Response model for GET /api/v1/customer/subscription/status."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/subscription/portal



class ApiV1CustomerSubscriptionPortalResponse(BaseModel):
    """Response model for POST /api/v1/customer/subscription/portal."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-cloning/clone



class ApiV1VoiceCloningCloneResponse(BaseModel):
    """Response model for POST /api/v1/voice-cloning/clone."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-cloning/quota



class ApiV1VoiceCloningQuotaResponse(BaseModel):
    """Response model for GET /api/v1/voice-cloning/quota."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-cloning/jobs



class ApiV1VoiceCloningJobsResponse(BaseModel):
    """Response model for GET /api/v1/voice-cloning/jobs."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-cloning/jobs/{job_id}



class ApiV1VoiceCloningJobs{jobId}Response(BaseModel):
    """Response model for GET /api/v1/voice-cloning/jobs/{job_id}."""


    class Config:
        from_attributes = True





class ApiV1VoiceCloningJobs{jobId}Response(BaseModel):
    """Response model for PATCH /api/v1/voice-cloning/jobs/{job_id}."""


    class Config:
        from_attributes = True





class ApiV1VoiceCloningJobs{jobId}Response(BaseModel):
    """Response model for DELETE /api/v1/voice-cloning/jobs/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-cloning/jobs/{job_id}/download



class ApiV1VoiceCloningJobs{jobId}DownloadResponse(BaseModel):
    """Response model for GET /api/v1/voice-cloning/jobs/{job_id}/download."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-cloning/jobs/{job_id}/regenerate



class ApiV1VoiceCloningJobs{jobId}RegenerateResponse(BaseModel):
    """Response model for POST /api/v1/voice-cloning/jobs/{job_id}/regenerate."""


    class Config:
        from_attributes = True




# Models for /api/v1/user-voices/upload



class ApiV1UserVoicesUploadResponse(BaseModel):
    """Response model for POST /api/v1/user-voices/upload."""


    class Config:
        from_attributes = True




# Models for /api/v1/user-voices/save-from-job/{job_id}



class ApiV1UserVoicesSaveFromJob{jobId}Response(BaseModel):
    """Response model for POST /api/v1/user-voices/save-from-job/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/user-voices



class ApiV1UserVoicesResponse(BaseModel):
    """Response model for GET /api/v1/user-voices."""


    class Config:
        from_attributes = True




# Models for /api/v1/user-voices/{voice_id}



class ApiV1UserVoices{voiceId}Response(BaseModel):
    """Response model for GET /api/v1/user-voices/{voice_id}."""


    class Config:
        from_attributes = True





class ApiV1UserVoices{voiceId}Response(BaseModel):
    """Response model for PATCH /api/v1/user-voices/{voice_id}."""


    class Config:
        from_attributes = True





class ApiV1UserVoices{voiceId}Response(BaseModel):
    """Response model for DELETE /api/v1/user-voices/{voice_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/user-voices/{voice_id}/download



class ApiV1UserVoices{voiceId}DownloadResponse(BaseModel):
    """Response model for GET /api/v1/user-voices/{voice_id}/download."""


    class Config:
        from_attributes = True




# Models for /api/v1/dev/preprocess



class ApiV1DevPreprocessResponse(BaseModel):
    """Response model for POST /api/v1/dev/preprocess."""


    class Config:
        from_attributes = True




# Models for /api/v1/dev/voice-clone/create



class ApiV1DevVoiceCloneCreateResponse(BaseModel):
    """Response model for POST /api/v1/dev/voice-clone/create."""


    class Config:
        from_attributes = True




# Models for /api/v1/dev/voice-clone/status/{job_id}



class ApiV1DevVoiceCloneStatus{jobId}Response(BaseModel):
    """Response model for GET /api/v1/dev/voice-clone/status/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/dev/voice-clone/result/{job_id}



class ApiV1DevVoiceCloneResult{jobId}Response(BaseModel):
    """Response model for GET /api/v1/dev/voice-clone/result/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/dev/status



class ApiV1DevStatusResponse(BaseModel):
    """Response model for GET /api/v1/dev/status."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-creator/languages



class ApiV1VoiceCreatorLanguagesResponse(BaseModel):
    """Response model for GET /api/v1/voice-creator/languages."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-creator/voices



class ApiV1VoiceCreatorVoicesResponse(BaseModel):
    """Response model for GET /api/v1/voice-creator/voices."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-creator/voices/{voice_id}/promo



class ApiV1VoiceCreatorVoices{voiceId}PromoResponse(BaseModel):
    """Response model for GET /api/v1/voice-creator/voices/{voice_id}/promo."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-creator/synthesize



class ApiV1VoiceCreatorSynthesizeResponse(BaseModel):
    """Response model for POST /api/v1/voice-creator/synthesize."""


    class Config:
        from_attributes = True




# Models for /api/v1/voice-creator/health



class ApiV1VoiceCreatorHealthResponse(BaseModel):
    """Response model for GET /api/v1/voice-creator/health."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/analyze



class ApiV1DubberAnalyzeResponse(BaseModel):
    """Response model for POST /api/v1/dubber/analyze."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/analyze/{analyze_id}



class ApiV1DubberAnalyze{analyzeId}Response(BaseModel):
    """Response model for GET /api/v1/dubber/analyze/{analyze_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample



class ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse(BaseModel):
    """Response model for GET /api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/analyze/{analyze_id}/translate



class ApiV1DubberAnalyze{analyzeId}TranslateResponse(BaseModel):
    """Response model for POST /api/v1/dubber/analyze/{analyze_id}/translate."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/translate/{translate_id}



class ApiV1DubberTranslate{translateId}Response(BaseModel):
    """Response model for GET /api/v1/dubber/translate/{translate_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs



class ApiV1DubberJobsResponse(BaseModel):
    """Response model for POST /api/v1/dubber/jobs."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}



class ApiV1DubberJobs{jobId}Response(BaseModel):
    """Response model for GET /api/v1/dubber/jobs/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/result



class ApiV1DubberJobs{jobId}ResultResponse(BaseModel):
    """Response model for GET /api/v1/dubber/jobs/{job_id}/result."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/original



class ApiV1DubberJobs{jobId}OriginalResponse(BaseModel):
    """Response model for GET /api/v1/dubber/jobs/{job_id}/original."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/segments



class ApiV1DubberJobs{jobId}SegmentsResponse(BaseModel):
    """Response model for GET /api/v1/dubber/jobs/{job_id}/segments."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/segments/{index}/audio



class ApiV1DubberJobs{jobId}Segments{index}AudioResponse(BaseModel):
    """Response model for GET /api/v1/dubber/jobs/{job_id}/segments/{index}/audio."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate



class ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse(BaseModel):
    """Response model for POST /api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/waveform



class ApiV1DubberJobs{jobId}WaveformResponse(BaseModel):
    """Response model for GET /api/v1/dubber/jobs/{job_id}/waveform."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/jobs/{job_id}/studio-export



class ApiV1DubberJobs{jobId}StudioExportResponse(BaseModel):
    """Response model for POST /api/v1/dubber/jobs/{job_id}/studio-export."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/subtitle/create



class ApiV1DubberSubtitleCreateResponse(BaseModel):
    """Response model for POST /api/v1/dubber/subtitle/create."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/subtitle/{job_id}



class ApiV1DubberSubtitle{jobId}Response(BaseModel):
    """Response model for GET /api/v1/dubber/subtitle/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/subtitle/{job_id}/srt



class ApiV1DubberSubtitle{jobId}SrtResponse(BaseModel):
    """Response model for GET /api/v1/dubber/subtitle/{job_id}/srt."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/subtitle/{job_id}/vtt



class ApiV1DubberSubtitle{jobId}VttResponse(BaseModel):
    """Response model for GET /api/v1/dubber/subtitle/{job_id}/vtt."""


    class Config:
        from_attributes = True




# Models for /api/v1/dubber/subtitle/{job_id}/video



class ApiV1DubberSubtitle{jobId}VideoResponse(BaseModel):
    """Response model for GET /api/v1/dubber/subtitle/{job_id}/video."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions



class ApiV1ChatbotSessionsResponse(BaseModel):
    """Response model for POST /api/v1/chatbot/sessions."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions/{session_id}



class ApiV1ChatbotSessions{sessionId}Response(BaseModel):
    """Response model for GET /api/v1/chatbot/sessions/{session_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions/{session_id}/media



class ApiV1ChatbotSessions{sessionId}MediaResponse(BaseModel):
    """Response model for POST /api/v1/chatbot/sessions/{session_id}/media."""


    class Config:
        from_attributes = True





class ApiV1ChatbotSessions{sessionId}MediaResponse(BaseModel):
    """Response model for GET /api/v1/chatbot/sessions/{session_id}/media."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions/{session_id}/media/{media_id}



class ApiV1ChatbotSessions{sessionId}Media{mediaId}Response(BaseModel):
    """Response model for DELETE /api/v1/chatbot/sessions/{session_id}/media/{media_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions/{session_id}/preview



class ApiV1ChatbotSessions{sessionId}PreviewResponse(BaseModel):
    """Response model for GET /api/v1/chatbot/sessions/{session_id}/preview."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions/{session_id}/cancel



class ApiV1ChatbotSessions{sessionId}CancelResponse(BaseModel):
    """Response model for POST /api/v1/chatbot/sessions/{session_id}/cancel."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/sessions/{session_id}/clear



class ApiV1ChatbotSessions{sessionId}ClearResponse(BaseModel):
    """Response model for POST /api/v1/chatbot/sessions/{session_id}/clear."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/meta/tts



class ApiV1ChatbotMetaTtsResponse(BaseModel):
    """Response model for GET /api/v1/chatbot/meta/tts."""


    class Config:
        from_attributes = True




# Models for /api/v1/chatbot/meta/ai_transition



class ApiV1ChatbotMetaAiTransitionResponse(BaseModel):
    """Response model for GET /api/v1/chatbot/meta/ai_transition."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/listings



class ApiV1CustomerMarketplaceListingsResponse(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/listings."""


    class Config:
        from_attributes = True





class ApiV1CustomerMarketplaceListingsResponse(BaseModel):
    """Response model for POST /api/v1/customer/marketplace/listings."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/listings/mine



class ApiV1CustomerMarketplaceListingsMineResponse(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/listings/mine."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/listings/{listing_id}



class ApiV1CustomerMarketplaceListings{listingId}Response(BaseModel):
    """Response model for DELETE /api/v1/customer/marketplace/listings/{listing_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/listings/{listing_id}/preview-audio



class ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/listings/{listing_id}/preview-audio."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/offers



class ApiV1CustomerMarketplaceOffersResponse(BaseModel):
    """Response model for POST /api/v1/customer/marketplace/offers."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/offers/incoming



class ApiV1CustomerMarketplaceOffersIncomingResponse(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/offers/incoming."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/offers/sent



class ApiV1CustomerMarketplaceOffersSentResponse(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/offers/sent."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/offers/{offer_id}/respond



class ApiV1CustomerMarketplaceOffers{offerId}RespondResponse(BaseModel):
    """Response model for PATCH /api/v1/customer/marketplace/offers/{offer_id}/respond."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/consents/{offer_id}/sign



class ApiV1CustomerMarketplaceConsents{offerId}SignResponse(BaseModel):
    """Response model for POST /api/v1/customer/marketplace/consents/{offer_id}/sign."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/consents/offer/{offer_id}



class ApiV1CustomerMarketplaceConsentsOffer{offerId}Response(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/consents/offer/{offer_id}."""


    class Config:
        from_attributes = True




# Models for /api/v1/customer/marketplace/consents/{consent_id}/pdf



class ApiV1CustomerMarketplaceConsents{consentId}PdfResponse(BaseModel):
    """Response model for GET /api/v1/customer/marketplace/consents/{consent_id}/pdf."""


    class Config:
        from_attributes = True




# Models for /api/v1/lead/submit



class ApiV1LeadSubmitResponse(BaseModel):
    """Response model for POST /api/v1/lead/submit."""


    class Config:
        from_attributes = True




# Models for /api/sdk/v1/voice-cloning/clone



class ApiSdkV1VoiceCloningCloneResponse(BaseModel):
    """Response model for POST /api/sdk/v1/voice-cloning/clone."""


    class Config:
        from_attributes = True




# Models for /api/sdk/v1/voice-cloning/jobs/{job_id}



class ApiSdkV1VoiceCloningJobs{jobId}Response(BaseModel):
    """Response model for GET /api/sdk/v1/voice-cloning/jobs/{job_id}."""


    class Config:
        from_attributes = True




# Models for /api/sdk/v1/voice-cloning/jobs/{job_id}/download



class ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse(BaseModel):
    """Response model for GET /api/sdk/v1/voice-cloning/jobs/{job_id}/download."""


    class Config:
        from_attributes = True




# Models for /api/sdk/v1/voice-cloning/usage



class ApiSdkV1VoiceCloningUsageResponse(BaseModel):
    """Response model for GET /api/sdk/v1/voice-cloning/usage."""


    class Config:
        from_attributes = True



