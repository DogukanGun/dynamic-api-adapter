use anyhow::Result;
use serde::{Deserialize, Serialize};


#[derive(Debug, Deserialize, Serialize)]
pub struct HealthResponse {




    pub status: String,



}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthRegisterActorResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthRegisterSuperadminResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthRegisterCustomerResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthLoginResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthForgotPasswordResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthResetPasswordResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthForceChangePasswordResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthVerifyEmailResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AuthRefreshResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProfileMeResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProfileChangePasswordResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProfileAvatarResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProfileAvatar{userId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyRegisterResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Agency{studioId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyStaffResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyStaff{memberId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyStaff{memberId}DeactivateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyStaff{memberId}ActivateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyStaff{memberId}RoleResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyInvitationsResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyInvitations{invitationId}ResendResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1AgencyInvitations{invitationId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsPackagesResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsPackages{packageId}Response {
















}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsPackagesAllAdminResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsPackages{packageId}ActivateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsPackages{packageId}DeactivateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioUpgradeResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioDowngradeResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioDowngradeCancelResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioCancelResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioHistoryResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioCurrentResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioPortalResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1SubscriptionsStudioResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1NotificationsResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1NotificationsUnreadCountResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Notifications{notificationId}ReadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1NotificationsReadAllResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Notifications{notificationId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1NotificationsStreamResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1NotificationsTestTriggerResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProjectsResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Projects{projectId}Response {
















}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Projects{projectId}InviteActorResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProjectsInvitations{invitationId}AcceptResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProjectsInvitations{invitationId}RejectResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Projects{projectId}ActorsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProjectsInvitationsMyInvitationsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Projects{projectId}ConsentRequestResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1Projects{projectId}ConsentsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProjectsConsents{consentId}ApproveResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ProjectsConsents{consentId}RejectResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ContractsVoiceRightsUploadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ContractsNdaUploadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ActorsSearchResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1WebhooksStripeResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsProjectsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsProjects{paymentId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsProjectsByProject{projectId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsFeeBreakdownResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsPayoutsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsPayoutsExecuteResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsPayouts{payoutId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1PaymentsPayoutsPendingListResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerSubscriptionResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerSubscriptionHistoryResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerSubscriptionStatusResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerSubscriptionPortalResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCloningCloneResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCloningQuotaResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCloningJobsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCloningJobs{jobId}Response {
















}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCloningJobs{jobId}DownloadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCloningJobs{jobId}RegenerateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1UserVoicesUploadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1UserVoicesSaveFromJob{jobId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1UserVoicesResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1UserVoices{voiceId}Response {
















}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1UserVoices{voiceId}DownloadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DevPreprocessResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DevVoiceCloneCreateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DevVoiceCloneStatus{jobId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DevVoiceCloneResult{jobId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DevStatusResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCreatorLanguagesResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCreatorVoicesResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCreatorVoices{voiceId}PromoResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCreatorSynthesizeResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1VoiceCreatorHealthResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberAnalyzeResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberAnalyze{analyzeId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberAnalyze{analyzeId}TranslateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberTranslate{translateId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}ResultResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}OriginalResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}SegmentsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}Segments{index}AudioResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}WaveformResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberJobs{jobId}StudioExportResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberSubtitleCreateResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberSubtitle{jobId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberSubtitle{jobId}SrtResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberSubtitle{jobId}VttResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1DubberSubtitle{jobId}VideoResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessionsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessions{sessionId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessions{sessionId}MediaResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessions{sessionId}Media{mediaId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessions{sessionId}PreviewResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessions{sessionId}CancelResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotSessions{sessionId}ClearResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotMetaTtsResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1ChatbotMetaAiTransitionResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceListingsResponse {











}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceListingsMineResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceListings{listingId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceOffersResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceOffersIncomingResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceOffersSentResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceOffers{offerId}RespondResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceConsents{offerId}SignResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceConsentsOffer{offerId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1CustomerMarketplaceConsents{consentId}PdfResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiV1LeadSubmitResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiSdkV1VoiceCloningCloneResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiSdkV1VoiceCloningJobs{jobId}Response {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse {






}

#[derive(Debug, Deserialize, Serialize)]
pub struct ApiSdkV1VoiceCloningUsageResponse {






}


pub struct Client {
    base_url: String,
    client: reqwest::Client,
}

impl Client {
    pub fn new(base_url: &str) -> Self {
        Self {
            base_url: base_url.to_string(),
            client: reqwest::Client::new(),
        }
    }



    pub async fn health_get(&self) -> Result<HealthResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/health"))
            .send()
            .await?
            .json::<HealthResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_register_actor_post(&self) -> Result<ApiV1AuthRegisterActorResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/register/actor"))
            .send()
            .await?
            .json::<ApiV1AuthRegisterActorResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_register_superadmin_post(&self) -> Result<ApiV1AuthRegisterSuperadminResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/register/superadmin"))
            .send()
            .await?
            .json::<ApiV1AuthRegisterSuperadminResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_register_customer_post(&self) -> Result<ApiV1AuthRegisterCustomerResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/register/customer"))
            .send()
            .await?
            .json::<ApiV1AuthRegisterCustomerResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_login_post(&self) -> Result<ApiV1AuthLoginResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/login"))
            .send()
            .await?
            .json::<ApiV1AuthLoginResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_forgot_password_post(&self) -> Result<ApiV1AuthForgotPasswordResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/forgot-password"))
            .send()
            .await?
            .json::<ApiV1AuthForgotPasswordResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_reset_password_post(&self) -> Result<ApiV1AuthResetPasswordResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/reset-password"))
            .send()
            .await?
            .json::<ApiV1AuthResetPasswordResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_force_change_password_post(&self) -> Result<ApiV1AuthForceChangePasswordResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/force-change-password"))
            .send()
            .await?
            .json::<ApiV1AuthForceChangePasswordResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_verify_email_post(&self) -> Result<ApiV1AuthVerifyEmailResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/verify-email"))
            .send()
            .await?
            .json::<ApiV1AuthVerifyEmailResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_auth_refresh_post(&self) -> Result<ApiV1AuthRefreshResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/auth/refresh"))
            .send()
            .await?
            .json::<ApiV1AuthRefreshResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_profile_me_get(&self) -> Result<ApiV1ProfileMeResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/profile/me"))
            .send()
            .await?
            .json::<ApiV1ProfileMeResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_profile_me_patch(&self) -> Result<ApiV1ProfileMeResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/profile/me"))
            .send()
            .await?
            .json::<ApiV1ProfileMeResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_profile_change_password_post(&self) -> Result<ApiV1ProfileChangePasswordResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/profile/change-password"))
            .send()
            .await?
            .json::<ApiV1ProfileChangePasswordResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_profile_avatar_post(&self) -> Result<ApiV1ProfileAvatarResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/profile/avatar"))
            .send()
            .await?
            .json::<ApiV1ProfileAvatarResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_profile_avatar__user_id_get(&self) -> Result<ApiV1ProfileAvatar{userId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/profile/avatar/{user_id}"))
            .send()
            .await?
            .json::<ApiV1ProfileAvatar{userId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_register_post(&self) -> Result<ApiV1AgencyRegisterResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/agency/register"))
            .send()
            .await?
            .json::<ApiV1AgencyRegisterResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency__studio_id_delete(&self) -> Result<ApiV1Agency{studioId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/agency/{studio_id}"))
            .send()
            .await?
            .json::<ApiV1Agency{studioId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_staff_get(&self) -> Result<ApiV1AgencyStaffResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/agency/staff"))
            .send()
            .await?
            .json::<ApiV1AgencyStaffResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_agency_staff_post(&self) -> Result<ApiV1AgencyStaffResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/agency/staff"))
            .send()
            .await?
            .json::<ApiV1AgencyStaffResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_staff__member_id_delete(&self) -> Result<ApiV1AgencyStaff{memberId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/agency/staff/{member_id}"))
            .send()
            .await?
            .json::<ApiV1AgencyStaff{memberId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_staff__member_id_deactivate_patch(&self) -> Result<ApiV1AgencyStaff{memberId}DeactivateResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/agency/staff/{member_id}/deactivate"))
            .send()
            .await?
            .json::<ApiV1AgencyStaff{memberId}DeactivateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_staff__member_id_activate_patch(&self) -> Result<ApiV1AgencyStaff{memberId}ActivateResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/agency/staff/{member_id}/activate"))
            .send()
            .await?
            .json::<ApiV1AgencyStaff{memberId}ActivateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_staff__member_id_role_patch(&self) -> Result<ApiV1AgencyStaff{memberId}RoleResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/agency/staff/{member_id}/role"))
            .send()
            .await?
            .json::<ApiV1AgencyStaff{memberId}RoleResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_invitations_get(&self) -> Result<ApiV1AgencyInvitationsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/agency/invitations"))
            .send()
            .await?
            .json::<ApiV1AgencyInvitationsResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_agency_invitations_post(&self) -> Result<ApiV1AgencyInvitationsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/agency/invitations"))
            .send()
            .await?
            .json::<ApiV1AgencyInvitationsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_invitations__invitation_id_resend_post(&self) -> Result<ApiV1AgencyInvitations{invitationId}ResendResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/agency/invitations/{invitation_id}/resend"))
            .send()
            .await?
            .json::<ApiV1AgencyInvitations{invitationId}ResendResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_agency_invitations__invitation_id_delete(&self) -> Result<ApiV1AgencyInvitations{invitationId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/agency/invitations/{invitation_id}"))
            .send()
            .await?
            .json::<ApiV1AgencyInvitations{invitationId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_packages_get(&self) -> Result<ApiV1SubscriptionsPackagesResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackagesResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_subscriptions_packages_post(&self) -> Result<ApiV1SubscriptionsPackagesResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackagesResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_packages__package_id_get(&self) -> Result<ApiV1SubscriptionsPackages{packageId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages/{package_id}"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackages{packageId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_subscriptions_packages__package_id_patch(&self) -> Result<ApiV1SubscriptionsPackages{packageId}Response> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages/{package_id}"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackages{packageId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_subscriptions_packages__package_id_delete(&self) -> Result<ApiV1SubscriptionsPackages{packageId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages/{package_id}"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackages{packageId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_packages_all_admin_get(&self) -> Result<ApiV1SubscriptionsPackagesAllAdminResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages/all/admin"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackagesAllAdminResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_packages__package_id_activate_patch(&self) -> Result<ApiV1SubscriptionsPackages{packageId}ActivateResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages/{package_id}/activate"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackages{packageId}ActivateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_packages__package_id_deactivate_patch(&self) -> Result<ApiV1SubscriptionsPackages{packageId}DeactivateResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/subscriptions/packages/{package_id}/deactivate"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsPackages{packageId}DeactivateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_upgrade_post(&self) -> Result<ApiV1SubscriptionsStudioUpgradeResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/upgrade"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioUpgradeResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_downgrade_post(&self) -> Result<ApiV1SubscriptionsStudioDowngradeResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/downgrade"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioDowngradeResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_downgrade_cancel_delete(&self) -> Result<ApiV1SubscriptionsStudioDowngradeCancelResponse> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/downgrade/cancel"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioDowngradeCancelResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_cancel_post(&self) -> Result<ApiV1SubscriptionsStudioCancelResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/cancel"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioCancelResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_history_get(&self) -> Result<ApiV1SubscriptionsStudioHistoryResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/history"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioHistoryResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_current_get(&self) -> Result<ApiV1SubscriptionsStudioCurrentResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/current"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioCurrentResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_portal_post(&self) -> Result<ApiV1SubscriptionsStudioPortalResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio/portal"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioPortalResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_subscriptions_studio_post(&self) -> Result<ApiV1SubscriptionsStudioResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/subscriptions/studio"))
            .send()
            .await?
            .json::<ApiV1SubscriptionsStudioResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications_get(&self) -> Result<ApiV1NotificationsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/notifications"))
            .send()
            .await?
            .json::<ApiV1NotificationsResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_notifications_delete(&self) -> Result<ApiV1NotificationsResponse> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/notifications"))
            .send()
            .await?
            .json::<ApiV1NotificationsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications_unread_count_get(&self) -> Result<ApiV1NotificationsUnreadCountResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/notifications/unread-count"))
            .send()
            .await?
            .json::<ApiV1NotificationsUnreadCountResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications__notification_id_read_patch(&self) -> Result<ApiV1Notifications{notificationId}ReadResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/notifications/{notification_id}/read"))
            .send()
            .await?
            .json::<ApiV1Notifications{notificationId}ReadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications_read_all_patch(&self) -> Result<ApiV1NotificationsReadAllResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/notifications/read-all"))
            .send()
            .await?
            .json::<ApiV1NotificationsReadAllResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications__notification_id_delete(&self) -> Result<ApiV1Notifications{notificationId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/notifications/{notification_id}"))
            .send()
            .await?
            .json::<ApiV1Notifications{notificationId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications_stream_get(&self) -> Result<ApiV1NotificationsStreamResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/notifications/stream"))
            .send()
            .await?
            .json::<ApiV1NotificationsStreamResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_notifications_test_trigger_post(&self) -> Result<ApiV1NotificationsTestTriggerResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/notifications/test/trigger"))
            .send()
            .await?
            .json::<ApiV1NotificationsTestTriggerResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects_post(&self) -> Result<ApiV1ProjectsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects"))
            .send()
            .await?
            .json::<ApiV1ProjectsResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_projects_get(&self) -> Result<ApiV1ProjectsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/projects"))
            .send()
            .await?
            .json::<ApiV1ProjectsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects__project_id_get(&self) -> Result<ApiV1Projects{projectId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_projects__project_id_patch(&self) -> Result<ApiV1Projects{projectId}Response> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_projects__project_id_delete(&self) -> Result<ApiV1Projects{projectId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects__project_id_invite_actor_post(&self) -> Result<ApiV1Projects{projectId}InviteActorResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}/invite-actor"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}InviteActorResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects_invitations__invitation_id_accept_post(&self) -> Result<ApiV1ProjectsInvitations{invitationId}AcceptResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects/invitations/{invitation_id}/accept"))
            .send()
            .await?
            .json::<ApiV1ProjectsInvitations{invitationId}AcceptResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects_invitations__invitation_id_reject_post(&self) -> Result<ApiV1ProjectsInvitations{invitationId}RejectResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects/invitations/{invitation_id}/reject"))
            .send()
            .await?
            .json::<ApiV1ProjectsInvitations{invitationId}RejectResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects__project_id_actors_get(&self) -> Result<ApiV1Projects{projectId}ActorsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}/actors"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}ActorsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects_invitations_my_invitations_get(&self) -> Result<ApiV1ProjectsInvitationsMyInvitationsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/projects/invitations/my-invitations"))
            .send()
            .await?
            .json::<ApiV1ProjectsInvitationsMyInvitationsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects__project_id_consent_request_post(&self) -> Result<ApiV1Projects{projectId}ConsentRequestResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}/consent-request"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}ConsentRequestResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects__project_id_consents_get(&self) -> Result<ApiV1Projects{projectId}ConsentsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/projects/{project_id}/consents"))
            .send()
            .await?
            .json::<ApiV1Projects{projectId}ConsentsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects_consents__consent_id_approve_post(&self) -> Result<ApiV1ProjectsConsents{consentId}ApproveResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects/consents/{consent_id}/approve"))
            .send()
            .await?
            .json::<ApiV1ProjectsConsents{consentId}ApproveResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_projects_consents__consent_id_reject_post(&self) -> Result<ApiV1ProjectsConsents{consentId}RejectResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/projects/consents/{consent_id}/reject"))
            .send()
            .await?
            .json::<ApiV1ProjectsConsents{consentId}RejectResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_contracts_voice_rights_upload_post(&self) -> Result<ApiV1ContractsVoiceRightsUploadResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/contracts/voice-rights/upload"))
            .send()
            .await?
            .json::<ApiV1ContractsVoiceRightsUploadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_contracts_nda_upload_post(&self) -> Result<ApiV1ContractsNdaUploadResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/contracts/nda/upload"))
            .send()
            .await?
            .json::<ApiV1ContractsNdaUploadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_actors_search_get(&self) -> Result<ApiV1ActorsSearchResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/actors/search"))
            .send()
            .await?
            .json::<ApiV1ActorsSearchResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_webhooks_stripe_post(&self) -> Result<ApiV1WebhooksStripeResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/webhooks/stripe"))
            .send()
            .await?
            .json::<ApiV1WebhooksStripeResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_projects_post(&self) -> Result<ApiV1PaymentsProjectsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/payments/projects"))
            .send()
            .await?
            .json::<ApiV1PaymentsProjectsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_projects__payment_id_get(&self) -> Result<ApiV1PaymentsProjects{paymentId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/payments/projects/{payment_id}"))
            .send()
            .await?
            .json::<ApiV1PaymentsProjects{paymentId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_projects_by_project__project_id_get(&self) -> Result<ApiV1PaymentsProjectsByProject{projectId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/payments/projects/by-project/{project_id}"))
            .send()
            .await?
            .json::<ApiV1PaymentsProjectsByProject{projectId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_fee_breakdown_get(&self) -> Result<ApiV1PaymentsFeeBreakdownResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/payments/fee-breakdown"))
            .send()
            .await?
            .json::<ApiV1PaymentsFeeBreakdownResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_payouts_post(&self) -> Result<ApiV1PaymentsPayoutsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/payments/payouts"))
            .send()
            .await?
            .json::<ApiV1PaymentsPayoutsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_payouts_execute_post(&self) -> Result<ApiV1PaymentsPayoutsExecuteResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/payments/payouts/execute"))
            .send()
            .await?
            .json::<ApiV1PaymentsPayoutsExecuteResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_payouts__payout_id_get(&self) -> Result<ApiV1PaymentsPayouts{payoutId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/payments/payouts/{payout_id}"))
            .send()
            .await?
            .json::<ApiV1PaymentsPayouts{payoutId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_payments_payouts_pending_list_get(&self) -> Result<ApiV1PaymentsPayoutsPendingListResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/payments/payouts/pending/list"))
            .send()
            .await?
            .json::<ApiV1PaymentsPayoutsPendingListResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_subscription_get(&self) -> Result<ApiV1CustomerSubscriptionResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/subscription"))
            .send()
            .await?
            .json::<ApiV1CustomerSubscriptionResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_customer_subscription_post(&self) -> Result<ApiV1CustomerSubscriptionResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/customer/subscription"))
            .send()
            .await?
            .json::<ApiV1CustomerSubscriptionResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_subscription_history_get(&self) -> Result<ApiV1CustomerSubscriptionHistoryResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/subscription/history"))
            .send()
            .await?
            .json::<ApiV1CustomerSubscriptionHistoryResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_subscription_status_get(&self) -> Result<ApiV1CustomerSubscriptionStatusResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/subscription/status"))
            .send()
            .await?
            .json::<ApiV1CustomerSubscriptionStatusResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_subscription_portal_post(&self) -> Result<ApiV1CustomerSubscriptionPortalResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/customer/subscription/portal"))
            .send()
            .await?
            .json::<ApiV1CustomerSubscriptionPortalResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_cloning_clone_post(&self) -> Result<ApiV1VoiceCloningCloneResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/clone"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningCloneResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_cloning_quota_get(&self) -> Result<ApiV1VoiceCloningQuotaResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/quota"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningQuotaResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_cloning_jobs_get(&self) -> Result<ApiV1VoiceCloningJobsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/jobs"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningJobsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_cloning_jobs__job_id_get(&self) -> Result<ApiV1VoiceCloningJobs{jobId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/jobs/{job_id}"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningJobs{jobId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_voice_cloning_jobs__job_id_patch(&self) -> Result<ApiV1VoiceCloningJobs{jobId}Response> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/jobs/{job_id}"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningJobs{jobId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_voice_cloning_jobs__job_id_delete(&self) -> Result<ApiV1VoiceCloningJobs{jobId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/jobs/{job_id}"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningJobs{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_cloning_jobs__job_id_download_get(&self) -> Result<ApiV1VoiceCloningJobs{jobId}DownloadResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/jobs/{job_id}/download"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningJobs{jobId}DownloadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_cloning_jobs__job_id_regenerate_post(&self) -> Result<ApiV1VoiceCloningJobs{jobId}RegenerateResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/voice-cloning/jobs/{job_id}/regenerate"))
            .send()
            .await?
            .json::<ApiV1VoiceCloningJobs{jobId}RegenerateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_user_voices_upload_post(&self) -> Result<ApiV1UserVoicesUploadResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/user-voices/upload"))
            .send()
            .await?
            .json::<ApiV1UserVoicesUploadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_user_voices_save_from_job__job_id_post(&self) -> Result<ApiV1UserVoicesSaveFromJob{jobId}Response> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/user-voices/save-from-job/{job_id}"))
            .send()
            .await?
            .json::<ApiV1UserVoicesSaveFromJob{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_user_voices_get(&self) -> Result<ApiV1UserVoicesResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/user-voices"))
            .send()
            .await?
            .json::<ApiV1UserVoicesResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_user_voices__voice_id_get(&self) -> Result<ApiV1UserVoices{voiceId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/user-voices/{voice_id}"))
            .send()
            .await?
            .json::<ApiV1UserVoices{voiceId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_user_voices__voice_id_patch(&self) -> Result<ApiV1UserVoices{voiceId}Response> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/user-voices/{voice_id}"))
            .send()
            .await?
            .json::<ApiV1UserVoices{voiceId}Response>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_user_voices__voice_id_delete(&self) -> Result<ApiV1UserVoices{voiceId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/user-voices/{voice_id}"))
            .send()
            .await?
            .json::<ApiV1UserVoices{voiceId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_user_voices__voice_id_download_get(&self) -> Result<ApiV1UserVoices{voiceId}DownloadResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/user-voices/{voice_id}/download"))
            .send()
            .await?
            .json::<ApiV1UserVoices{voiceId}DownloadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dev_preprocess_post(&self) -> Result<ApiV1DevPreprocessResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dev/preprocess"))
            .send()
            .await?
            .json::<ApiV1DevPreprocessResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dev_voice_clone_create_post(&self) -> Result<ApiV1DevVoiceCloneCreateResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dev/voice-clone/create"))
            .send()
            .await?
            .json::<ApiV1DevVoiceCloneCreateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dev_voice_clone_status__job_id_get(&self) -> Result<ApiV1DevVoiceCloneStatus{jobId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dev/voice-clone/status/{job_id}"))
            .send()
            .await?
            .json::<ApiV1DevVoiceCloneStatus{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dev_voice_clone_result__job_id_get(&self) -> Result<ApiV1DevVoiceCloneResult{jobId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dev/voice-clone/result/{job_id}"))
            .send()
            .await?
            .json::<ApiV1DevVoiceCloneResult{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dev_status_get(&self) -> Result<ApiV1DevStatusResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dev/status"))
            .send()
            .await?
            .json::<ApiV1DevStatusResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_creator_languages_get(&self) -> Result<ApiV1VoiceCreatorLanguagesResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-creator/languages"))
            .send()
            .await?
            .json::<ApiV1VoiceCreatorLanguagesResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_creator_voices_get(&self) -> Result<ApiV1VoiceCreatorVoicesResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-creator/voices"))
            .send()
            .await?
            .json::<ApiV1VoiceCreatorVoicesResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_creator_voices__voice_id_promo_get(&self) -> Result<ApiV1VoiceCreatorVoices{voiceId}PromoResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-creator/voices/{voice_id}/promo"))
            .send()
            .await?
            .json::<ApiV1VoiceCreatorVoices{voiceId}PromoResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_creator_synthesize_post(&self) -> Result<ApiV1VoiceCreatorSynthesizeResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/voice-creator/synthesize"))
            .send()
            .await?
            .json::<ApiV1VoiceCreatorSynthesizeResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_voice_creator_health_get(&self) -> Result<ApiV1VoiceCreatorHealthResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/voice-creator/health"))
            .send()
            .await?
            .json::<ApiV1VoiceCreatorHealthResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_analyze_post(&self) -> Result<ApiV1DubberAnalyzeResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dubber/analyze"))
            .send()
            .await?
            .json::<ApiV1DubberAnalyzeResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_analyze__analyze_id_get(&self) -> Result<ApiV1DubberAnalyze{analyzeId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/analyze/{analyze_id}"))
            .send()
            .await?
            .json::<ApiV1DubberAnalyze{analyzeId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_analyze__analyze_id_speakers__label_sample_get(&self) -> Result<ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample"))
            .send()
            .await?
            .json::<ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_analyze__analyze_id_translate_post(&self) -> Result<ApiV1DubberAnalyze{analyzeId}TranslateResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dubber/analyze/{analyze_id}/translate"))
            .send()
            .await?
            .json::<ApiV1DubberAnalyze{analyzeId}TranslateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_translate__translate_id_get(&self) -> Result<ApiV1DubberTranslate{translateId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/translate/{translate_id}"))
            .send()
            .await?
            .json::<ApiV1DubberTranslate{translateId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs_post(&self) -> Result<ApiV1DubberJobsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs"))
            .send()
            .await?
            .json::<ApiV1DubberJobsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_get(&self) -> Result<ApiV1DubberJobs{jobId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_result_get(&self) -> Result<ApiV1DubberJobs{jobId}ResultResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/result"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}ResultResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_original_get(&self) -> Result<ApiV1DubberJobs{jobId}OriginalResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/original"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}OriginalResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_segments_get(&self) -> Result<ApiV1DubberJobs{jobId}SegmentsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/segments"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}SegmentsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_segments__index_audio_get(&self) -> Result<ApiV1DubberJobs{jobId}Segments{index}AudioResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/segments/{index}/audio"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}Segments{index}AudioResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_segments__index_regenerate_post(&self) -> Result<ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_waveform_get(&self) -> Result<ApiV1DubberJobs{jobId}WaveformResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/waveform"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}WaveformResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_jobs__job_id_studio_export_post(&self) -> Result<ApiV1DubberJobs{jobId}StudioExportResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dubber/jobs/{job_id}/studio-export"))
            .send()
            .await?
            .json::<ApiV1DubberJobs{jobId}StudioExportResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_subtitle_create_post(&self) -> Result<ApiV1DubberSubtitleCreateResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/dubber/subtitle/create"))
            .send()
            .await?
            .json::<ApiV1DubberSubtitleCreateResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_subtitle__job_id_get(&self) -> Result<ApiV1DubberSubtitle{jobId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/subtitle/{job_id}"))
            .send()
            .await?
            .json::<ApiV1DubberSubtitle{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_subtitle__job_id_srt_get(&self) -> Result<ApiV1DubberSubtitle{jobId}SrtResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/subtitle/{job_id}/srt"))
            .send()
            .await?
            .json::<ApiV1DubberSubtitle{jobId}SrtResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_subtitle__job_id_vtt_get(&self) -> Result<ApiV1DubberSubtitle{jobId}VttResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/subtitle/{job_id}/vtt"))
            .send()
            .await?
            .json::<ApiV1DubberSubtitle{jobId}VttResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_dubber_subtitle__job_id_video_get(&self) -> Result<ApiV1DubberSubtitle{jobId}VideoResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/dubber/subtitle/{job_id}/video"))
            .send()
            .await?
            .json::<ApiV1DubberSubtitle{jobId}VideoResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions_post(&self) -> Result<ApiV1ChatbotSessionsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessionsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions__session_id_get(&self) -> Result<ApiV1ChatbotSessions{sessionId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions__session_id_media_post(&self) -> Result<ApiV1ChatbotSessions{sessionId}MediaResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}/media"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}MediaResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_chatbot_sessions__session_id_media_get(&self) -> Result<ApiV1ChatbotSessions{sessionId}MediaResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}/media"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}MediaResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions__session_id_media__media_id_delete(&self) -> Result<ApiV1ChatbotSessions{sessionId}Media{mediaId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}/media/{media_id}"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}Media{mediaId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions__session_id_preview_get(&self) -> Result<ApiV1ChatbotSessions{sessionId}PreviewResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}/preview"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}PreviewResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions__session_id_cancel_post(&self) -> Result<ApiV1ChatbotSessions{sessionId}CancelResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}/cancel"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}CancelResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_sessions__session_id_clear_post(&self) -> Result<ApiV1ChatbotSessions{sessionId}ClearResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/chatbot/sessions/{session_id}/clear"))
            .send()
            .await?
            .json::<ApiV1ChatbotSessions{sessionId}ClearResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_meta_tts_get(&self) -> Result<ApiV1ChatbotMetaTtsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/chatbot/meta/tts"))
            .send()
            .await?
            .json::<ApiV1ChatbotMetaTtsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_chatbot_meta_ai_transition_get(&self) -> Result<ApiV1ChatbotMetaAiTransitionResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/chatbot/meta/ai_transition"))
            .send()
            .await?
            .json::<ApiV1ChatbotMetaAiTransitionResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_listings_get(&self) -> Result<ApiV1CustomerMarketplaceListingsResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/listings"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceListingsResponse>()
            .await?;
        Ok(resp)
    }

    pub async fn api_v1_customer_marketplace_listings_post(&self) -> Result<ApiV1CustomerMarketplaceListingsResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/listings"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceListingsResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_listings_mine_get(&self) -> Result<ApiV1CustomerMarketplaceListingsMineResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/listings/mine"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceListingsMineResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_listings__listing_id_delete(&self) -> Result<ApiV1CustomerMarketplaceListings{listingId}Response> {
        let resp = self
            .client
            .delete(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/listings/{listing_id}"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceListings{listingId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_listings__listing_id_preview_audio_get(&self) -> Result<ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/listings/{listing_id}/preview-audio"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_offers_post(&self) -> Result<ApiV1CustomerMarketplaceOffersResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/offers"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceOffersResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_offers_incoming_get(&self) -> Result<ApiV1CustomerMarketplaceOffersIncomingResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/offers/incoming"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceOffersIncomingResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_offers_sent_get(&self) -> Result<ApiV1CustomerMarketplaceOffersSentResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/offers/sent"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceOffersSentResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_offers__offer_id_respond_patch(&self) -> Result<ApiV1CustomerMarketplaceOffers{offerId}RespondResponse> {
        let resp = self
            .client
            .patch(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/offers/{offer_id}/respond"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceOffers{offerId}RespondResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_consents__offer_id_sign_post(&self) -> Result<ApiV1CustomerMarketplaceConsents{offerId}SignResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/consents/{offer_id}/sign"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceConsents{offerId}SignResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_consents_offer__offer_id_get(&self) -> Result<ApiV1CustomerMarketplaceConsentsOffer{offerId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/consents/offer/{offer_id}"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceConsentsOffer{offerId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_customer_marketplace_consents__consent_id_pdf_get(&self) -> Result<ApiV1CustomerMarketplaceConsents{consentId}PdfResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/v1/customer/marketplace/consents/{consent_id}/pdf"))
            .send()
            .await?
            .json::<ApiV1CustomerMarketplaceConsents{consentId}PdfResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_v1_lead_submit_post(&self) -> Result<ApiV1LeadSubmitResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/v1/lead/submit"))
            .send()
            .await?
            .json::<ApiV1LeadSubmitResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_sdk_v1_voice_cloning_clone_post(&self) -> Result<ApiSdkV1VoiceCloningCloneResponse> {
        let resp = self
            .client
            .post(&format!("{}{}", self.base_url, "/api/sdk/v1/voice-cloning/clone"))
            .send()
            .await?
            .json::<ApiSdkV1VoiceCloningCloneResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_sdk_v1_voice_cloning_jobs__job_id_get(&self) -> Result<ApiSdkV1VoiceCloningJobs{jobId}Response> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/sdk/v1/voice-cloning/jobs/{job_id}"))
            .send()
            .await?
            .json::<ApiSdkV1VoiceCloningJobs{jobId}Response>()
            .await?;
        Ok(resp)
    }



    pub async fn api_sdk_v1_voice_cloning_jobs__job_id_download_get(&self) -> Result<ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/sdk/v1/voice-cloning/jobs/{job_id}/download"))
            .send()
            .await?
            .json::<ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse>()
            .await?;
        Ok(resp)
    }



    pub async fn api_sdk_v1_voice_cloning_usage_get(&self) -> Result<ApiSdkV1VoiceCloningUsageResponse> {
        let resp = self
            .client
            .get(&format!("{}{}", self.base_url, "/api/sdk/v1/voice-cloning/usage"))
            .send()
            .await?
            .json::<ApiSdkV1VoiceCloningUsageResponse>()
            .await?;
        Ok(resp)
    }


}