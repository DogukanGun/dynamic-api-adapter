package com.apiclient;

import com.fasterxml.jackson.databind.ObjectMapper;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.URI;
import java.util.*;


class HealthResponse {




    public String status;



}

class ApiV1AuthRegisterActorResponse {






}

class ApiV1AuthRegisterSuperadminResponse {






}

class ApiV1AuthRegisterCustomerResponse {






}

class ApiV1AuthLoginResponse {






}

class ApiV1AuthForgotPasswordResponse {






}

class ApiV1AuthResetPasswordResponse {






}

class ApiV1AuthForceChangePasswordResponse {






}

class ApiV1AuthVerifyEmailResponse {






}

class ApiV1AuthRefreshResponse {






}

class ApiV1ProfileMeResponse {











}

class ApiV1ProfileChangePasswordResponse {






}

class ApiV1ProfileAvatarResponse {






}

class ApiV1ProfileAvatar{userId}Response {






}

class ApiV1AgencyRegisterResponse {






}

class ApiV1Agency{studioId}Response {






}

class ApiV1AgencyStaffResponse {











}

class ApiV1AgencyStaff{memberId}Response {






}

class ApiV1AgencyStaff{memberId}DeactivateResponse {






}

class ApiV1AgencyStaff{memberId}ActivateResponse {






}

class ApiV1AgencyStaff{memberId}RoleResponse {






}

class ApiV1AgencyInvitationsResponse {











}

class ApiV1AgencyInvitations{invitationId}ResendResponse {






}

class ApiV1AgencyInvitations{invitationId}Response {






}

class ApiV1SubscriptionsPackagesResponse {











}

class ApiV1SubscriptionsPackages{packageId}Response {
















}

class ApiV1SubscriptionsPackagesAllAdminResponse {






}

class ApiV1SubscriptionsPackages{packageId}ActivateResponse {






}

class ApiV1SubscriptionsPackages{packageId}DeactivateResponse {






}

class ApiV1SubscriptionsStudioUpgradeResponse {






}

class ApiV1SubscriptionsStudioDowngradeResponse {






}

class ApiV1SubscriptionsStudioDowngradeCancelResponse {






}

class ApiV1SubscriptionsStudioCancelResponse {






}

class ApiV1SubscriptionsStudioHistoryResponse {






}

class ApiV1SubscriptionsStudioCurrentResponse {






}

class ApiV1SubscriptionsStudioPortalResponse {






}

class ApiV1SubscriptionsStudioResponse {






}

class ApiV1NotificationsResponse {











}

class ApiV1NotificationsUnreadCountResponse {






}

class ApiV1Notifications{notificationId}ReadResponse {






}

class ApiV1NotificationsReadAllResponse {






}

class ApiV1Notifications{notificationId}Response {






}

class ApiV1NotificationsStreamResponse {






}

class ApiV1NotificationsTestTriggerResponse {






}

class ApiV1ProjectsResponse {











}

class ApiV1Projects{projectId}Response {
















}

class ApiV1Projects{projectId}InviteActorResponse {






}

class ApiV1ProjectsInvitations{invitationId}AcceptResponse {






}

class ApiV1ProjectsInvitations{invitationId}RejectResponse {






}

class ApiV1Projects{projectId}ActorsResponse {






}

class ApiV1ProjectsInvitationsMyInvitationsResponse {






}

class ApiV1Projects{projectId}ConsentRequestResponse {






}

class ApiV1Projects{projectId}ConsentsResponse {






}

class ApiV1ProjectsConsents{consentId}ApproveResponse {






}

class ApiV1ProjectsConsents{consentId}RejectResponse {






}

class ApiV1ContractsVoiceRightsUploadResponse {






}

class ApiV1ContractsNdaUploadResponse {






}

class ApiV1ActorsSearchResponse {






}

class ApiV1WebhooksStripeResponse {






}

class ApiV1PaymentsProjectsResponse {






}

class ApiV1PaymentsProjects{paymentId}Response {






}

class ApiV1PaymentsProjectsByProject{projectId}Response {






}

class ApiV1PaymentsFeeBreakdownResponse {






}

class ApiV1PaymentsPayoutsResponse {






}

class ApiV1PaymentsPayoutsExecuteResponse {






}

class ApiV1PaymentsPayouts{payoutId}Response {






}

class ApiV1PaymentsPayoutsPendingListResponse {






}

class ApiV1CustomerSubscriptionResponse {











}

class ApiV1CustomerSubscriptionHistoryResponse {






}

class ApiV1CustomerSubscriptionStatusResponse {






}

class ApiV1CustomerSubscriptionPortalResponse {






}

class ApiV1VoiceCloningCloneResponse {






}

class ApiV1VoiceCloningQuotaResponse {






}

class ApiV1VoiceCloningJobsResponse {






}

class ApiV1VoiceCloningJobs{jobId}Response {
















}

class ApiV1VoiceCloningJobs{jobId}DownloadResponse {






}

class ApiV1VoiceCloningJobs{jobId}RegenerateResponse {






}

class ApiV1UserVoicesUploadResponse {






}

class ApiV1UserVoicesSaveFromJob{jobId}Response {






}

class ApiV1UserVoicesResponse {






}

class ApiV1UserVoices{voiceId}Response {
















}

class ApiV1UserVoices{voiceId}DownloadResponse {






}

class ApiV1DevPreprocessResponse {






}

class ApiV1DevVoiceCloneCreateResponse {






}

class ApiV1DevVoiceCloneStatus{jobId}Response {






}

class ApiV1DevVoiceCloneResult{jobId}Response {






}

class ApiV1DevStatusResponse {






}

class ApiV1VoiceCreatorLanguagesResponse {






}

class ApiV1VoiceCreatorVoicesResponse {






}

class ApiV1VoiceCreatorVoices{voiceId}PromoResponse {






}

class ApiV1VoiceCreatorSynthesizeResponse {






}

class ApiV1VoiceCreatorHealthResponse {






}

class ApiV1DubberAnalyzeResponse {






}

class ApiV1DubberAnalyze{analyzeId}Response {






}

class ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse {






}

class ApiV1DubberAnalyze{analyzeId}TranslateResponse {






}

class ApiV1DubberTranslate{translateId}Response {






}

class ApiV1DubberJobsResponse {






}

class ApiV1DubberJobs{jobId}Response {






}

class ApiV1DubberJobs{jobId}ResultResponse {






}

class ApiV1DubberJobs{jobId}OriginalResponse {






}

class ApiV1DubberJobs{jobId}SegmentsResponse {






}

class ApiV1DubberJobs{jobId}Segments{index}AudioResponse {






}

class ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse {






}

class ApiV1DubberJobs{jobId}WaveformResponse {






}

class ApiV1DubberJobs{jobId}StudioExportResponse {






}

class ApiV1DubberSubtitleCreateResponse {






}

class ApiV1DubberSubtitle{jobId}Response {






}

class ApiV1DubberSubtitle{jobId}SrtResponse {






}

class ApiV1DubberSubtitle{jobId}VttResponse {






}

class ApiV1DubberSubtitle{jobId}VideoResponse {






}

class ApiV1ChatbotSessionsResponse {






}

class ApiV1ChatbotSessions{sessionId}Response {






}

class ApiV1ChatbotSessions{sessionId}MediaResponse {











}

class ApiV1ChatbotSessions{sessionId}Media{mediaId}Response {






}

class ApiV1ChatbotSessions{sessionId}PreviewResponse {






}

class ApiV1ChatbotSessions{sessionId}CancelResponse {






}

class ApiV1ChatbotSessions{sessionId}ClearResponse {






}

class ApiV1ChatbotMetaTtsResponse {






}

class ApiV1ChatbotMetaAiTransitionResponse {






}

class ApiV1CustomerMarketplaceListingsResponse {











}

class ApiV1CustomerMarketplaceListingsMineResponse {






}

class ApiV1CustomerMarketplaceListings{listingId}Response {






}

class ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse {






}

class ApiV1CustomerMarketplaceOffersResponse {






}

class ApiV1CustomerMarketplaceOffersIncomingResponse {






}

class ApiV1CustomerMarketplaceOffersSentResponse {






}

class ApiV1CustomerMarketplaceOffers{offerId}RespondResponse {






}

class ApiV1CustomerMarketplaceConsents{offerId}SignResponse {






}

class ApiV1CustomerMarketplaceConsentsOffer{offerId}Response {






}

class ApiV1CustomerMarketplaceConsents{consentId}PdfResponse {






}

class ApiV1LeadSubmitResponse {






}

class ApiSdkV1VoiceCloningCloneResponse {






}

class ApiSdkV1VoiceCloningJobs{jobId}Response {






}

class ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse {






}

class ApiSdkV1VoiceCloningUsageResponse {






}


public class BeVyonicaComClient {
    private final String baseUrl;
    private final HttpClient client;
    private final ObjectMapper mapper;

    public BeVyonicaComClient(String baseUrl) {
        this.baseUrl = baseUrl;
        this.client = HttpClient.newHttpClient();
        this.mapper = new ObjectMapper();
    }



    public HealthResponse health_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/health"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), HealthResponse.class);
    }



    public ApiV1AuthRegisterActorResponse api_v1_auth_register_actor_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/register/actor"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthRegisterActorResponse.class);
    }



    public ApiV1AuthRegisterSuperadminResponse api_v1_auth_register_superadmin_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/register/superadmin"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthRegisterSuperadminResponse.class);
    }



    public ApiV1AuthRegisterCustomerResponse api_v1_auth_register_customer_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/register/customer"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthRegisterCustomerResponse.class);
    }



    public ApiV1AuthLoginResponse api_v1_auth_login_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/login"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthLoginResponse.class);
    }



    public ApiV1AuthForgotPasswordResponse api_v1_auth_forgot_password_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/forgot-password"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthForgotPasswordResponse.class);
    }



    public ApiV1AuthResetPasswordResponse api_v1_auth_reset_password_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/reset-password"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthResetPasswordResponse.class);
    }



    public ApiV1AuthForceChangePasswordResponse api_v1_auth_force_change_password_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/force-change-password"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthForceChangePasswordResponse.class);
    }



    public ApiV1AuthVerifyEmailResponse api_v1_auth_verify_email_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/verify-email"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthVerifyEmailResponse.class);
    }



    public ApiV1AuthRefreshResponse api_v1_auth_refresh_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/auth/refresh"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AuthRefreshResponse.class);
    }



    public ApiV1ProfileMeResponse api_v1_profile_me_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/profile/me"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProfileMeResponse.class);
    }

    public ApiV1ProfileMeResponse api_v1_profile_me_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/profile/me"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProfileMeResponse.class);
    }



    public ApiV1ProfileChangePasswordResponse api_v1_profile_change_password_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/profile/change-password"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProfileChangePasswordResponse.class);
    }



    public ApiV1ProfileAvatarResponse api_v1_profile_avatar_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/profile/avatar"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProfileAvatarResponse.class);
    }



    public ApiV1ProfileAvatar{userId}Response api_v1_profile_avatar__user_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/profile/avatar/{user_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProfileAvatar{userId}Response.class);
    }



    public ApiV1AgencyRegisterResponse api_v1_agency_register_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/register"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyRegisterResponse.class);
    }



    public ApiV1Agency{studioId}Response api_v1_agency__studio_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/{studio_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Agency{studioId}Response.class);
    }



    public ApiV1AgencyStaffResponse api_v1_agency_staff_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/staff"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyStaffResponse.class);
    }

    public ApiV1AgencyStaffResponse api_v1_agency_staff_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/staff"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyStaffResponse.class);
    }



    public ApiV1AgencyStaff{memberId}Response api_v1_agency_staff__member_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/staff/{member_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyStaff{memberId}Response.class);
    }



    public ApiV1AgencyStaff{memberId}DeactivateResponse api_v1_agency_staff__member_id_deactivate_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/staff/{member_id}/deactivate"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyStaff{memberId}DeactivateResponse.class);
    }



    public ApiV1AgencyStaff{memberId}ActivateResponse api_v1_agency_staff__member_id_activate_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/staff/{member_id}/activate"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyStaff{memberId}ActivateResponse.class);
    }



    public ApiV1AgencyStaff{memberId}RoleResponse api_v1_agency_staff__member_id_role_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/staff/{member_id}/role"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyStaff{memberId}RoleResponse.class);
    }



    public ApiV1AgencyInvitationsResponse api_v1_agency_invitations_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/invitations"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyInvitationsResponse.class);
    }

    public ApiV1AgencyInvitationsResponse api_v1_agency_invitations_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/invitations"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyInvitationsResponse.class);
    }



    public ApiV1AgencyInvitations{invitationId}ResendResponse api_v1_agency_invitations__invitation_id_resend_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/invitations/{invitation_id}/resend"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyInvitations{invitationId}ResendResponse.class);
    }



    public ApiV1AgencyInvitations{invitationId}Response api_v1_agency_invitations__invitation_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/agency/invitations/{invitation_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1AgencyInvitations{invitationId}Response.class);
    }



    public ApiV1SubscriptionsPackagesResponse api_v1_subscriptions_packages_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackagesResponse.class);
    }

    public ApiV1SubscriptionsPackagesResponse api_v1_subscriptions_packages_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackagesResponse.class);
    }



    public ApiV1SubscriptionsPackages{packageId}Response api_v1_subscriptions_packages__package_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages/{package_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackages{packageId}Response.class);
    }

    public ApiV1SubscriptionsPackages{packageId}Response api_v1_subscriptions_packages__package_id_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages/{package_id}"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackages{packageId}Response.class);
    }

    public ApiV1SubscriptionsPackages{packageId}Response api_v1_subscriptions_packages__package_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages/{package_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackages{packageId}Response.class);
    }



    public ApiV1SubscriptionsPackagesAllAdminResponse api_v1_subscriptions_packages_all_admin_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages/all/admin"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackagesAllAdminResponse.class);
    }



    public ApiV1SubscriptionsPackages{packageId}ActivateResponse api_v1_subscriptions_packages__package_id_activate_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages/{package_id}/activate"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackages{packageId}ActivateResponse.class);
    }



    public ApiV1SubscriptionsPackages{packageId}DeactivateResponse api_v1_subscriptions_packages__package_id_deactivate_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/packages/{package_id}/deactivate"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsPackages{packageId}DeactivateResponse.class);
    }



    public ApiV1SubscriptionsStudioUpgradeResponse api_v1_subscriptions_studio_upgrade_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/upgrade"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioUpgradeResponse.class);
    }



    public ApiV1SubscriptionsStudioDowngradeResponse api_v1_subscriptions_studio_downgrade_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/downgrade"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioDowngradeResponse.class);
    }



    public ApiV1SubscriptionsStudioDowngradeCancelResponse api_v1_subscriptions_studio_downgrade_cancel_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/downgrade/cancel"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioDowngradeCancelResponse.class);
    }



    public ApiV1SubscriptionsStudioCancelResponse api_v1_subscriptions_studio_cancel_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/cancel"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioCancelResponse.class);
    }



    public ApiV1SubscriptionsStudioHistoryResponse api_v1_subscriptions_studio_history_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/history"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioHistoryResponse.class);
    }



    public ApiV1SubscriptionsStudioCurrentResponse api_v1_subscriptions_studio_current_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/current"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioCurrentResponse.class);
    }



    public ApiV1SubscriptionsStudioPortalResponse api_v1_subscriptions_studio_portal_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio/portal"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioPortalResponse.class);
    }



    public ApiV1SubscriptionsStudioResponse api_v1_subscriptions_studio_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/subscriptions/studio"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1SubscriptionsStudioResponse.class);
    }



    public ApiV1NotificationsResponse api_v1_notifications_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1NotificationsResponse.class);
    }

    public ApiV1NotificationsResponse api_v1_notifications_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1NotificationsResponse.class);
    }



    public ApiV1NotificationsUnreadCountResponse api_v1_notifications_unread_count_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications/unread-count"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1NotificationsUnreadCountResponse.class);
    }



    public ApiV1Notifications{notificationId}ReadResponse api_v1_notifications__notification_id_read_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications/{notification_id}/read"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Notifications{notificationId}ReadResponse.class);
    }



    public ApiV1NotificationsReadAllResponse api_v1_notifications_read_all_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications/read-all"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1NotificationsReadAllResponse.class);
    }



    public ApiV1Notifications{notificationId}Response api_v1_notifications__notification_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications/{notification_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Notifications{notificationId}Response.class);
    }



    public ApiV1NotificationsStreamResponse api_v1_notifications_stream_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications/stream"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1NotificationsStreamResponse.class);
    }



    public ApiV1NotificationsTestTriggerResponse api_v1_notifications_test_trigger_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/notifications/test/trigger"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1NotificationsTestTriggerResponse.class);
    }



    public ApiV1ProjectsResponse api_v1_projects_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsResponse.class);
    }

    public ApiV1ProjectsResponse api_v1_projects_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsResponse.class);
    }



    public ApiV1Projects{projectId}Response api_v1_projects__project_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}Response.class);
    }

    public ApiV1Projects{projectId}Response api_v1_projects__project_id_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}Response.class);
    }

    public ApiV1Projects{projectId}Response api_v1_projects__project_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}Response.class);
    }



    public ApiV1Projects{projectId}InviteActorResponse api_v1_projects__project_id_invite_actor_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}/invite-actor"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}InviteActorResponse.class);
    }



    public ApiV1ProjectsInvitations{invitationId}AcceptResponse api_v1_projects_invitations__invitation_id_accept_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/invitations/{invitation_id}/accept"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsInvitations{invitationId}AcceptResponse.class);
    }



    public ApiV1ProjectsInvitations{invitationId}RejectResponse api_v1_projects_invitations__invitation_id_reject_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/invitations/{invitation_id}/reject"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsInvitations{invitationId}RejectResponse.class);
    }



    public ApiV1Projects{projectId}ActorsResponse api_v1_projects__project_id_actors_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}/actors"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}ActorsResponse.class);
    }



    public ApiV1ProjectsInvitationsMyInvitationsResponse api_v1_projects_invitations_my_invitations_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/invitations/my-invitations"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsInvitationsMyInvitationsResponse.class);
    }



    public ApiV1Projects{projectId}ConsentRequestResponse api_v1_projects__project_id_consent_request_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}/consent-request"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}ConsentRequestResponse.class);
    }



    public ApiV1Projects{projectId}ConsentsResponse api_v1_projects__project_id_consents_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/{project_id}/consents"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1Projects{projectId}ConsentsResponse.class);
    }



    public ApiV1ProjectsConsents{consentId}ApproveResponse api_v1_projects_consents__consent_id_approve_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/consents/{consent_id}/approve"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsConsents{consentId}ApproveResponse.class);
    }



    public ApiV1ProjectsConsents{consentId}RejectResponse api_v1_projects_consents__consent_id_reject_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/projects/consents/{consent_id}/reject"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ProjectsConsents{consentId}RejectResponse.class);
    }



    public ApiV1ContractsVoiceRightsUploadResponse api_v1_contracts_voice_rights_upload_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/contracts/voice-rights/upload"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ContractsVoiceRightsUploadResponse.class);
    }



    public ApiV1ContractsNdaUploadResponse api_v1_contracts_nda_upload_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/contracts/nda/upload"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ContractsNdaUploadResponse.class);
    }



    public ApiV1ActorsSearchResponse api_v1_actors_search_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/actors/search"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ActorsSearchResponse.class);
    }



    public ApiV1WebhooksStripeResponse api_v1_webhooks_stripe_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/webhooks/stripe"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1WebhooksStripeResponse.class);
    }



    public ApiV1PaymentsProjectsResponse api_v1_payments_projects_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/projects"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsProjectsResponse.class);
    }



    public ApiV1PaymentsProjects{paymentId}Response api_v1_payments_projects__payment_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/projects/{payment_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsProjects{paymentId}Response.class);
    }



    public ApiV1PaymentsProjectsByProject{projectId}Response api_v1_payments_projects_by_project__project_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/projects/by-project/{project_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsProjectsByProject{projectId}Response.class);
    }



    public ApiV1PaymentsFeeBreakdownResponse api_v1_payments_fee_breakdown_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/fee-breakdown"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsFeeBreakdownResponse.class);
    }



    public ApiV1PaymentsPayoutsResponse api_v1_payments_payouts_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/payouts"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsPayoutsResponse.class);
    }



    public ApiV1PaymentsPayoutsExecuteResponse api_v1_payments_payouts_execute_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/payouts/execute"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsPayoutsExecuteResponse.class);
    }



    public ApiV1PaymentsPayouts{payoutId}Response api_v1_payments_payouts__payout_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/payouts/{payout_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsPayouts{payoutId}Response.class);
    }



    public ApiV1PaymentsPayoutsPendingListResponse api_v1_payments_payouts_pending_list_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/payments/payouts/pending/list"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1PaymentsPayoutsPendingListResponse.class);
    }



    public ApiV1CustomerSubscriptionResponse api_v1_customer_subscription_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/subscription"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerSubscriptionResponse.class);
    }

    public ApiV1CustomerSubscriptionResponse api_v1_customer_subscription_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/subscription"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerSubscriptionResponse.class);
    }



    public ApiV1CustomerSubscriptionHistoryResponse api_v1_customer_subscription_history_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/subscription/history"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerSubscriptionHistoryResponse.class);
    }



    public ApiV1CustomerSubscriptionStatusResponse api_v1_customer_subscription_status_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/subscription/status"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerSubscriptionStatusResponse.class);
    }



    public ApiV1CustomerSubscriptionPortalResponse api_v1_customer_subscription_portal_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/subscription/portal"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerSubscriptionPortalResponse.class);
    }



    public ApiV1VoiceCloningCloneResponse api_v1_voice_cloning_clone_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/clone"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningCloneResponse.class);
    }



    public ApiV1VoiceCloningQuotaResponse api_v1_voice_cloning_quota_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/quota"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningQuotaResponse.class);
    }



    public ApiV1VoiceCloningJobsResponse api_v1_voice_cloning_jobs_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/jobs"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningJobsResponse.class);
    }



    public ApiV1VoiceCloningJobs{jobId}Response api_v1_voice_cloning_jobs__job_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/jobs/{job_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningJobs{jobId}Response.class);
    }

    public ApiV1VoiceCloningJobs{jobId}Response api_v1_voice_cloning_jobs__job_id_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/jobs/{job_id}"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningJobs{jobId}Response.class);
    }

    public ApiV1VoiceCloningJobs{jobId}Response api_v1_voice_cloning_jobs__job_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/jobs/{job_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningJobs{jobId}Response.class);
    }



    public ApiV1VoiceCloningJobs{jobId}DownloadResponse api_v1_voice_cloning_jobs__job_id_download_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/jobs/{job_id}/download"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningJobs{jobId}DownloadResponse.class);
    }



    public ApiV1VoiceCloningJobs{jobId}RegenerateResponse api_v1_voice_cloning_jobs__job_id_regenerate_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-cloning/jobs/{job_id}/regenerate"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCloningJobs{jobId}RegenerateResponse.class);
    }



    public ApiV1UserVoicesUploadResponse api_v1_user_voices_upload_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices/upload"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoicesUploadResponse.class);
    }



    public ApiV1UserVoicesSaveFromJob{jobId}Response api_v1_user_voices_save_from_job__job_id_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices/save-from-job/{job_id}"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoicesSaveFromJob{jobId}Response.class);
    }



    public ApiV1UserVoicesResponse api_v1_user_voices_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoicesResponse.class);
    }



    public ApiV1UserVoices{voiceId}Response api_v1_user_voices__voice_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices/{voice_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoices{voiceId}Response.class);
    }

    public ApiV1UserVoices{voiceId}Response api_v1_user_voices__voice_id_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices/{voice_id}"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoices{voiceId}Response.class);
    }

    public ApiV1UserVoices{voiceId}Response api_v1_user_voices__voice_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices/{voice_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoices{voiceId}Response.class);
    }



    public ApiV1UserVoices{voiceId}DownloadResponse api_v1_user_voices__voice_id_download_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/user-voices/{voice_id}/download"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1UserVoices{voiceId}DownloadResponse.class);
    }



    public ApiV1DevPreprocessResponse api_v1_dev_preprocess_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dev/preprocess"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DevPreprocessResponse.class);
    }



    public ApiV1DevVoiceCloneCreateResponse api_v1_dev_voice_clone_create_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dev/voice-clone/create"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DevVoiceCloneCreateResponse.class);
    }



    public ApiV1DevVoiceCloneStatus{jobId}Response api_v1_dev_voice_clone_status__job_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dev/voice-clone/status/{job_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DevVoiceCloneStatus{jobId}Response.class);
    }



    public ApiV1DevVoiceCloneResult{jobId}Response api_v1_dev_voice_clone_result__job_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dev/voice-clone/result/{job_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DevVoiceCloneResult{jobId}Response.class);
    }



    public ApiV1DevStatusResponse api_v1_dev_status_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dev/status"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DevStatusResponse.class);
    }



    public ApiV1VoiceCreatorLanguagesResponse api_v1_voice_creator_languages_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-creator/languages"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCreatorLanguagesResponse.class);
    }



    public ApiV1VoiceCreatorVoicesResponse api_v1_voice_creator_voices_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-creator/voices"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCreatorVoicesResponse.class);
    }



    public ApiV1VoiceCreatorVoices{voiceId}PromoResponse api_v1_voice_creator_voices__voice_id_promo_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-creator/voices/{voice_id}/promo"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCreatorVoices{voiceId}PromoResponse.class);
    }



    public ApiV1VoiceCreatorSynthesizeResponse api_v1_voice_creator_synthesize_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-creator/synthesize"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCreatorSynthesizeResponse.class);
    }



    public ApiV1VoiceCreatorHealthResponse api_v1_voice_creator_health_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/voice-creator/health"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1VoiceCreatorHealthResponse.class);
    }



    public ApiV1DubberAnalyzeResponse api_v1_dubber_analyze_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/analyze"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberAnalyzeResponse.class);
    }



    public ApiV1DubberAnalyze{analyzeId}Response api_v1_dubber_analyze__analyze_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/analyze/{analyze_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberAnalyze{analyzeId}Response.class);
    }



    public ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse api_v1_dubber_analyze__analyze_id_speakers__label_sample_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse.class);
    }



    public ApiV1DubberAnalyze{analyzeId}TranslateResponse api_v1_dubber_analyze__analyze_id_translate_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/analyze/{analyze_id}/translate"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberAnalyze{analyzeId}TranslateResponse.class);
    }



    public ApiV1DubberTranslate{translateId}Response api_v1_dubber_translate__translate_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/translate/{translate_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberTranslate{translateId}Response.class);
    }



    public ApiV1DubberJobsResponse api_v1_dubber_jobs_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobsResponse.class);
    }



    public ApiV1DubberJobs{jobId}Response api_v1_dubber_jobs__job_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}Response.class);
    }



    public ApiV1DubberJobs{jobId}ResultResponse api_v1_dubber_jobs__job_id_result_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/result"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}ResultResponse.class);
    }



    public ApiV1DubberJobs{jobId}OriginalResponse api_v1_dubber_jobs__job_id_original_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/original"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}OriginalResponse.class);
    }



    public ApiV1DubberJobs{jobId}SegmentsResponse api_v1_dubber_jobs__job_id_segments_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/segments"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}SegmentsResponse.class);
    }



    public ApiV1DubberJobs{jobId}Segments{index}AudioResponse api_v1_dubber_jobs__job_id_segments__index_audio_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/segments/{index}/audio"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}Segments{index}AudioResponse.class);
    }



    public ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse api_v1_dubber_jobs__job_id_segments__index_regenerate_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse.class);
    }



    public ApiV1DubberJobs{jobId}WaveformResponse api_v1_dubber_jobs__job_id_waveform_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/waveform"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}WaveformResponse.class);
    }



    public ApiV1DubberJobs{jobId}StudioExportResponse api_v1_dubber_jobs__job_id_studio_export_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/jobs/{job_id}/studio-export"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberJobs{jobId}StudioExportResponse.class);
    }



    public ApiV1DubberSubtitleCreateResponse api_v1_dubber_subtitle_create_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/subtitle/create"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberSubtitleCreateResponse.class);
    }



    public ApiV1DubberSubtitle{jobId}Response api_v1_dubber_subtitle__job_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/subtitle/{job_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberSubtitle{jobId}Response.class);
    }



    public ApiV1DubberSubtitle{jobId}SrtResponse api_v1_dubber_subtitle__job_id_srt_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/subtitle/{job_id}/srt"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberSubtitle{jobId}SrtResponse.class);
    }



    public ApiV1DubberSubtitle{jobId}VttResponse api_v1_dubber_subtitle__job_id_vtt_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/subtitle/{job_id}/vtt"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberSubtitle{jobId}VttResponse.class);
    }



    public ApiV1DubberSubtitle{jobId}VideoResponse api_v1_dubber_subtitle__job_id_video_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/dubber/subtitle/{job_id}/video"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1DubberSubtitle{jobId}VideoResponse.class);
    }



    public ApiV1ChatbotSessionsResponse api_v1_chatbot_sessions_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessionsResponse.class);
    }



    public ApiV1ChatbotSessions{sessionId}Response api_v1_chatbot_sessions__session_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}Response.class);
    }



    public ApiV1ChatbotSessions{sessionId}MediaResponse api_v1_chatbot_sessions__session_id_media_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}/media"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}MediaResponse.class);
    }

    public ApiV1ChatbotSessions{sessionId}MediaResponse api_v1_chatbot_sessions__session_id_media_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}/media"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}MediaResponse.class);
    }



    public ApiV1ChatbotSessions{sessionId}Media{mediaId}Response api_v1_chatbot_sessions__session_id_media__media_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}/media/{media_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}Media{mediaId}Response.class);
    }



    public ApiV1ChatbotSessions{sessionId}PreviewResponse api_v1_chatbot_sessions__session_id_preview_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}/preview"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}PreviewResponse.class);
    }



    public ApiV1ChatbotSessions{sessionId}CancelResponse api_v1_chatbot_sessions__session_id_cancel_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}/cancel"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}CancelResponse.class);
    }



    public ApiV1ChatbotSessions{sessionId}ClearResponse api_v1_chatbot_sessions__session_id_clear_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/sessions/{session_id}/clear"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotSessions{sessionId}ClearResponse.class);
    }



    public ApiV1ChatbotMetaTtsResponse api_v1_chatbot_meta_tts_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/meta/tts"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotMetaTtsResponse.class);
    }



    public ApiV1ChatbotMetaAiTransitionResponse api_v1_chatbot_meta_ai_transition_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/chatbot/meta/ai_transition"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1ChatbotMetaAiTransitionResponse.class);
    }



    public ApiV1CustomerMarketplaceListingsResponse api_v1_customer_marketplace_listings_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/listings"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceListingsResponse.class);
    }

    public ApiV1CustomerMarketplaceListingsResponse api_v1_customer_marketplace_listings_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/listings"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceListingsResponse.class);
    }



    public ApiV1CustomerMarketplaceListingsMineResponse api_v1_customer_marketplace_listings_mine_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/listings/mine"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceListingsMineResponse.class);
    }



    public ApiV1CustomerMarketplaceListings{listingId}Response api_v1_customer_marketplace_listings__listing_id_delete() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/listings/{listing_id}"))
            .delete()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceListings{listingId}Response.class);
    }



    public ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse api_v1_customer_marketplace_listings__listing_id_preview_audio_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/listings/{listing_id}/preview-audio"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse.class);
    }



    public ApiV1CustomerMarketplaceOffersResponse api_v1_customer_marketplace_offers_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/offers"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceOffersResponse.class);
    }



    public ApiV1CustomerMarketplaceOffersIncomingResponse api_v1_customer_marketplace_offers_incoming_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/offers/incoming"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceOffersIncomingResponse.class);
    }



    public ApiV1CustomerMarketplaceOffersSentResponse api_v1_customer_marketplace_offers_sent_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/offers/sent"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceOffersSentResponse.class);
    }



    public ApiV1CustomerMarketplaceOffers{offerId}RespondResponse api_v1_customer_marketplace_offers__offer_id_respond_patch() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/offers/{offer_id}/respond"))
            .patch()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceOffers{offerId}RespondResponse.class);
    }



    public ApiV1CustomerMarketplaceConsents{offerId}SignResponse api_v1_customer_marketplace_consents__offer_id_sign_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/consents/{offer_id}/sign"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceConsents{offerId}SignResponse.class);
    }



    public ApiV1CustomerMarketplaceConsentsOffer{offerId}Response api_v1_customer_marketplace_consents_offer__offer_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/consents/offer/{offer_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceConsentsOffer{offerId}Response.class);
    }



    public ApiV1CustomerMarketplaceConsents{consentId}PdfResponse api_v1_customer_marketplace_consents__consent_id_pdf_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/customer/marketplace/consents/{consent_id}/pdf"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1CustomerMarketplaceConsents{consentId}PdfResponse.class);
    }



    public ApiV1LeadSubmitResponse api_v1_lead_submit_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/v1/lead/submit"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiV1LeadSubmitResponse.class);
    }



    public ApiSdkV1VoiceCloningCloneResponse api_sdk_v1_voice_cloning_clone_post() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/sdk/v1/voice-cloning/clone"))
            .post()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiSdkV1VoiceCloningCloneResponse.class);
    }



    public ApiSdkV1VoiceCloningJobs{jobId}Response api_sdk_v1_voice_cloning_jobs__job_id_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/sdk/v1/voice-cloning/jobs/{job_id}"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiSdkV1VoiceCloningJobs{jobId}Response.class);
    }



    public ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse api_sdk_v1_voice_cloning_jobs__job_id_download_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/sdk/v1/voice-cloning/jobs/{job_id}/download"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse.class);
    }



    public ApiSdkV1VoiceCloningUsageResponse api_sdk_v1_voice_cloning_usage_get() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "/api/sdk/v1/voice-cloning/usage"))
            .get()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), ApiSdkV1VoiceCloningUsageResponse.class);
    }


}