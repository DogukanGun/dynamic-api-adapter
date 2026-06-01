require 'faraday'
require 'json'

module ApiClient
  class Client
    # @param base_url [String]
    def initialize(base_url:)
      @base_url = base_url
      @conn = Faraday.new(url: base_url)
    end



    # GET /health
    # @return [Hash]
    def health_get
      response = @conn.get("/health")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/register/actor
    # @return [Hash]
    def api_v1_auth_register_actor_post
      response = @conn.post("/api/v1/auth/register/actor")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/register/superadmin
    # @return [Hash]
    def api_v1_auth_register_superadmin_post
      response = @conn.post("/api/v1/auth/register/superadmin")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/register/customer
    # @return [Hash]
    def api_v1_auth_register_customer_post
      response = @conn.post("/api/v1/auth/register/customer")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/login
    # @return [Hash]
    def api_v1_auth_login_post
      response = @conn.post("/api/v1/auth/login")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/forgot-password
    # @return [Hash]
    def api_v1_auth_forgot_password_post
      response = @conn.post("/api/v1/auth/forgot-password")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/reset-password
    # @return [Hash]
    def api_v1_auth_reset_password_post
      response = @conn.post("/api/v1/auth/reset-password")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/force-change-password
    # @return [Hash]
    def api_v1_auth_force_change_password_post
      response = @conn.post("/api/v1/auth/force-change-password")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/verify-email
    # @return [Hash]
    def api_v1_auth_verify_email_post
      response = @conn.post("/api/v1/auth/verify-email")
      JSON.parse(response.body)
    end



    # POST /api/v1/auth/refresh
    # @return [Hash]
    def api_v1_auth_refresh_post
      response = @conn.post("/api/v1/auth/refresh")
      JSON.parse(response.body)
    end



    # GET /api/v1/profile/me
    # @return [Hash]
    def api_v1_profile_me_get
      response = @conn.get("/api/v1/profile/me")
      JSON.parse(response.body)
    end

    # PATCH /api/v1/profile/me
    # @return [Hash]
    def api_v1_profile_me_patch
      response = @conn.patch("/api/v1/profile/me")
      JSON.parse(response.body)
    end



    # POST /api/v1/profile/change-password
    # @return [Hash]
    def api_v1_profile_change_password_post
      response = @conn.post("/api/v1/profile/change-password")
      JSON.parse(response.body)
    end



    # POST /api/v1/profile/avatar
    # @return [Hash]
    def api_v1_profile_avatar_post
      response = @conn.post("/api/v1/profile/avatar")
      JSON.parse(response.body)
    end



    # GET /api/v1/profile/avatar/{user_id}
    # @return [Hash]
    def api_v1_profile_avatar__user_id_get
      response = @conn.get("/api/v1/profile/avatar/{user_id}")
      JSON.parse(response.body)
    end



    # POST /api/v1/agency/register
    # @return [Hash]
    def api_v1_agency_register_post
      response = @conn.post("/api/v1/agency/register")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/agency/{studio_id}
    # @return [Hash]
    def api_v1_agency__studio_id_delete
      response = @conn.delete("/api/v1/agency/{studio_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/agency/staff
    # @return [Hash]
    def api_v1_agency_staff_get
      response = @conn.get("/api/v1/agency/staff")
      JSON.parse(response.body)
    end

    # POST /api/v1/agency/staff
    # @return [Hash]
    def api_v1_agency_staff_post
      response = @conn.post("/api/v1/agency/staff")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/agency/staff/{member_id}
    # @return [Hash]
    def api_v1_agency_staff__member_id_delete
      response = @conn.delete("/api/v1/agency/staff/{member_id}")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/agency/staff/{member_id}/deactivate
    # @return [Hash]
    def api_v1_agency_staff__member_id_deactivate_patch
      response = @conn.patch("/api/v1/agency/staff/{member_id}/deactivate")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/agency/staff/{member_id}/activate
    # @return [Hash]
    def api_v1_agency_staff__member_id_activate_patch
      response = @conn.patch("/api/v1/agency/staff/{member_id}/activate")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/agency/staff/{member_id}/role
    # @return [Hash]
    def api_v1_agency_staff__member_id_role_patch
      response = @conn.patch("/api/v1/agency/staff/{member_id}/role")
      JSON.parse(response.body)
    end



    # GET /api/v1/agency/invitations
    # @return [Hash]
    def api_v1_agency_invitations_get
      response = @conn.get("/api/v1/agency/invitations")
      JSON.parse(response.body)
    end

    # POST /api/v1/agency/invitations
    # @return [Hash]
    def api_v1_agency_invitations_post
      response = @conn.post("/api/v1/agency/invitations")
      JSON.parse(response.body)
    end



    # POST /api/v1/agency/invitations/{invitation_id}/resend
    # @return [Hash]
    def api_v1_agency_invitations__invitation_id_resend_post
      response = @conn.post("/api/v1/agency/invitations/{invitation_id}/resend")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/agency/invitations/{invitation_id}
    # @return [Hash]
    def api_v1_agency_invitations__invitation_id_delete
      response = @conn.delete("/api/v1/agency/invitations/{invitation_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/subscriptions/packages
    # @return [Hash]
    def api_v1_subscriptions_packages_get
      response = @conn.get("/api/v1/subscriptions/packages")
      JSON.parse(response.body)
    end

    # POST /api/v1/subscriptions/packages
    # @return [Hash]
    def api_v1_subscriptions_packages_post
      response = @conn.post("/api/v1/subscriptions/packages")
      JSON.parse(response.body)
    end



    # GET /api/v1/subscriptions/packages/{package_id}
    # @return [Hash]
    def api_v1_subscriptions_packages__package_id_get
      response = @conn.get("/api/v1/subscriptions/packages/{package_id}")
      JSON.parse(response.body)
    end

    # PATCH /api/v1/subscriptions/packages/{package_id}
    # @return [Hash]
    def api_v1_subscriptions_packages__package_id_patch
      response = @conn.patch("/api/v1/subscriptions/packages/{package_id}")
      JSON.parse(response.body)
    end

    # DELETE /api/v1/subscriptions/packages/{package_id}
    # @return [Hash]
    def api_v1_subscriptions_packages__package_id_delete
      response = @conn.delete("/api/v1/subscriptions/packages/{package_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/subscriptions/packages/all/admin
    # @return [Hash]
    def api_v1_subscriptions_packages_all_admin_get
      response = @conn.get("/api/v1/subscriptions/packages/all/admin")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/subscriptions/packages/{package_id}/activate
    # @return [Hash]
    def api_v1_subscriptions_packages__package_id_activate_patch
      response = @conn.patch("/api/v1/subscriptions/packages/{package_id}/activate")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/subscriptions/packages/{package_id}/deactivate
    # @return [Hash]
    def api_v1_subscriptions_packages__package_id_deactivate_patch
      response = @conn.patch("/api/v1/subscriptions/packages/{package_id}/deactivate")
      JSON.parse(response.body)
    end



    # POST /api/v1/subscriptions/studio/upgrade
    # @return [Hash]
    def api_v1_subscriptions_studio_upgrade_post
      response = @conn.post("/api/v1/subscriptions/studio/upgrade")
      JSON.parse(response.body)
    end



    # POST /api/v1/subscriptions/studio/downgrade
    # @return [Hash]
    def api_v1_subscriptions_studio_downgrade_post
      response = @conn.post("/api/v1/subscriptions/studio/downgrade")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/subscriptions/studio/downgrade/cancel
    # @return [Hash]
    def api_v1_subscriptions_studio_downgrade_cancel_delete
      response = @conn.delete("/api/v1/subscriptions/studio/downgrade/cancel")
      JSON.parse(response.body)
    end



    # POST /api/v1/subscriptions/studio/cancel
    # @return [Hash]
    def api_v1_subscriptions_studio_cancel_post
      response = @conn.post("/api/v1/subscriptions/studio/cancel")
      JSON.parse(response.body)
    end



    # GET /api/v1/subscriptions/studio/history
    # @return [Hash]
    def api_v1_subscriptions_studio_history_get
      response = @conn.get("/api/v1/subscriptions/studio/history")
      JSON.parse(response.body)
    end



    # GET /api/v1/subscriptions/studio/current
    # @return [Hash]
    def api_v1_subscriptions_studio_current_get
      response = @conn.get("/api/v1/subscriptions/studio/current")
      JSON.parse(response.body)
    end



    # POST /api/v1/subscriptions/studio/portal
    # @return [Hash]
    def api_v1_subscriptions_studio_portal_post
      response = @conn.post("/api/v1/subscriptions/studio/portal")
      JSON.parse(response.body)
    end



    # POST /api/v1/subscriptions/studio
    # @return [Hash]
    def api_v1_subscriptions_studio_post
      response = @conn.post("/api/v1/subscriptions/studio")
      JSON.parse(response.body)
    end



    # GET /api/v1/notifications
    # @return [Hash]
    def api_v1_notifications_get
      response = @conn.get("/api/v1/notifications")
      JSON.parse(response.body)
    end

    # DELETE /api/v1/notifications
    # @return [Hash]
    def api_v1_notifications_delete
      response = @conn.delete("/api/v1/notifications")
      JSON.parse(response.body)
    end



    # GET /api/v1/notifications/unread-count
    # @return [Hash]
    def api_v1_notifications_unread_count_get
      response = @conn.get("/api/v1/notifications/unread-count")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/notifications/{notification_id}/read
    # @return [Hash]
    def api_v1_notifications__notification_id_read_patch
      response = @conn.patch("/api/v1/notifications/{notification_id}/read")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/notifications/read-all
    # @return [Hash]
    def api_v1_notifications_read_all_patch
      response = @conn.patch("/api/v1/notifications/read-all")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/notifications/{notification_id}
    # @return [Hash]
    def api_v1_notifications__notification_id_delete
      response = @conn.delete("/api/v1/notifications/{notification_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/notifications/stream
    # @return [Hash]
    def api_v1_notifications_stream_get
      response = @conn.get("/api/v1/notifications/stream")
      JSON.parse(response.body)
    end



    # POST /api/v1/notifications/test/trigger
    # @return [Hash]
    def api_v1_notifications_test_trigger_post
      response = @conn.post("/api/v1/notifications/test/trigger")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects
    # @return [Hash]
    def api_v1_projects_post
      response = @conn.post("/api/v1/projects")
      JSON.parse(response.body)
    end

    # GET /api/v1/projects
    # @return [Hash]
    def api_v1_projects_get
      response = @conn.get("/api/v1/projects")
      JSON.parse(response.body)
    end



    # GET /api/v1/projects/{project_id}
    # @return [Hash]
    def api_v1_projects__project_id_get
      response = @conn.get("/api/v1/projects/{project_id}")
      JSON.parse(response.body)
    end

    # PATCH /api/v1/projects/{project_id}
    # @return [Hash]
    def api_v1_projects__project_id_patch
      response = @conn.patch("/api/v1/projects/{project_id}")
      JSON.parse(response.body)
    end

    # DELETE /api/v1/projects/{project_id}
    # @return [Hash]
    def api_v1_projects__project_id_delete
      response = @conn.delete("/api/v1/projects/{project_id}")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects/{project_id}/invite-actor
    # @return [Hash]
    def api_v1_projects__project_id_invite_actor_post
      response = @conn.post("/api/v1/projects/{project_id}/invite-actor")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects/invitations/{invitation_id}/accept
    # @return [Hash]
    def api_v1_projects_invitations__invitation_id_accept_post
      response = @conn.post("/api/v1/projects/invitations/{invitation_id}/accept")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects/invitations/{invitation_id}/reject
    # @return [Hash]
    def api_v1_projects_invitations__invitation_id_reject_post
      response = @conn.post("/api/v1/projects/invitations/{invitation_id}/reject")
      JSON.parse(response.body)
    end



    # GET /api/v1/projects/{project_id}/actors
    # @return [Hash]
    def api_v1_projects__project_id_actors_get
      response = @conn.get("/api/v1/projects/{project_id}/actors")
      JSON.parse(response.body)
    end



    # GET /api/v1/projects/invitations/my-invitations
    # @return [Hash]
    def api_v1_projects_invitations_my_invitations_get
      response = @conn.get("/api/v1/projects/invitations/my-invitations")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects/{project_id}/consent-request
    # @return [Hash]
    def api_v1_projects__project_id_consent_request_post
      response = @conn.post("/api/v1/projects/{project_id}/consent-request")
      JSON.parse(response.body)
    end



    # GET /api/v1/projects/{project_id}/consents
    # @return [Hash]
    def api_v1_projects__project_id_consents_get
      response = @conn.get("/api/v1/projects/{project_id}/consents")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects/consents/{consent_id}/approve
    # @return [Hash]
    def api_v1_projects_consents__consent_id_approve_post
      response = @conn.post("/api/v1/projects/consents/{consent_id}/approve")
      JSON.parse(response.body)
    end



    # POST /api/v1/projects/consents/{consent_id}/reject
    # @return [Hash]
    def api_v1_projects_consents__consent_id_reject_post
      response = @conn.post("/api/v1/projects/consents/{consent_id}/reject")
      JSON.parse(response.body)
    end



    # POST /api/v1/contracts/voice-rights/upload
    # @return [Hash]
    def api_v1_contracts_voice_rights_upload_post
      response = @conn.post("/api/v1/contracts/voice-rights/upload")
      JSON.parse(response.body)
    end



    # POST /api/v1/contracts/nda/upload
    # @return [Hash]
    def api_v1_contracts_nda_upload_post
      response = @conn.post("/api/v1/contracts/nda/upload")
      JSON.parse(response.body)
    end



    # GET /api/v1/actors/search
    # @return [Hash]
    def api_v1_actors_search_get
      response = @conn.get("/api/v1/actors/search")
      JSON.parse(response.body)
    end



    # POST /api/v1/webhooks/stripe
    # @return [Hash]
    def api_v1_webhooks_stripe_post
      response = @conn.post("/api/v1/webhooks/stripe")
      JSON.parse(response.body)
    end



    # POST /api/v1/payments/projects
    # @return [Hash]
    def api_v1_payments_projects_post
      response = @conn.post("/api/v1/payments/projects")
      JSON.parse(response.body)
    end



    # GET /api/v1/payments/projects/{payment_id}
    # @return [Hash]
    def api_v1_payments_projects__payment_id_get
      response = @conn.get("/api/v1/payments/projects/{payment_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/payments/projects/by-project/{project_id}
    # @return [Hash]
    def api_v1_payments_projects_by_project__project_id_get
      response = @conn.get("/api/v1/payments/projects/by-project/{project_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/payments/fee-breakdown
    # @return [Hash]
    def api_v1_payments_fee_breakdown_get
      response = @conn.get("/api/v1/payments/fee-breakdown")
      JSON.parse(response.body)
    end



    # POST /api/v1/payments/payouts
    # @return [Hash]
    def api_v1_payments_payouts_post
      response = @conn.post("/api/v1/payments/payouts")
      JSON.parse(response.body)
    end



    # POST /api/v1/payments/payouts/execute
    # @return [Hash]
    def api_v1_payments_payouts_execute_post
      response = @conn.post("/api/v1/payments/payouts/execute")
      JSON.parse(response.body)
    end



    # GET /api/v1/payments/payouts/{payout_id}
    # @return [Hash]
    def api_v1_payments_payouts__payout_id_get
      response = @conn.get("/api/v1/payments/payouts/{payout_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/payments/payouts/pending/list
    # @return [Hash]
    def api_v1_payments_payouts_pending_list_get
      response = @conn.get("/api/v1/payments/payouts/pending/list")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/subscription
    # @return [Hash]
    def api_v1_customer_subscription_get
      response = @conn.get("/api/v1/customer/subscription")
      JSON.parse(response.body)
    end

    # POST /api/v1/customer/subscription
    # @return [Hash]
    def api_v1_customer_subscription_post
      response = @conn.post("/api/v1/customer/subscription")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/subscription/history
    # @return [Hash]
    def api_v1_customer_subscription_history_get
      response = @conn.get("/api/v1/customer/subscription/history")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/subscription/status
    # @return [Hash]
    def api_v1_customer_subscription_status_get
      response = @conn.get("/api/v1/customer/subscription/status")
      JSON.parse(response.body)
    end



    # POST /api/v1/customer/subscription/portal
    # @return [Hash]
    def api_v1_customer_subscription_portal_post
      response = @conn.post("/api/v1/customer/subscription/portal")
      JSON.parse(response.body)
    end



    # POST /api/v1/voice-cloning/clone
    # @return [Hash]
    def api_v1_voice_cloning_clone_post
      response = @conn.post("/api/v1/voice-cloning/clone")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-cloning/quota
    # @return [Hash]
    def api_v1_voice_cloning_quota_get
      response = @conn.get("/api/v1/voice-cloning/quota")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-cloning/jobs
    # @return [Hash]
    def api_v1_voice_cloning_jobs_get
      response = @conn.get("/api/v1/voice-cloning/jobs")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-cloning/jobs/{job_id}
    # @return [Hash]
    def api_v1_voice_cloning_jobs__job_id_get
      response = @conn.get("/api/v1/voice-cloning/jobs/{job_id}")
      JSON.parse(response.body)
    end

    # PATCH /api/v1/voice-cloning/jobs/{job_id}
    # @return [Hash]
    def api_v1_voice_cloning_jobs__job_id_patch
      response = @conn.patch("/api/v1/voice-cloning/jobs/{job_id}")
      JSON.parse(response.body)
    end

    # DELETE /api/v1/voice-cloning/jobs/{job_id}
    # @return [Hash]
    def api_v1_voice_cloning_jobs__job_id_delete
      response = @conn.delete("/api/v1/voice-cloning/jobs/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-cloning/jobs/{job_id}/download
    # @return [Hash]
    def api_v1_voice_cloning_jobs__job_id_download_get
      response = @conn.get("/api/v1/voice-cloning/jobs/{job_id}/download")
      JSON.parse(response.body)
    end



    # POST /api/v1/voice-cloning/jobs/{job_id}/regenerate
    # @return [Hash]
    def api_v1_voice_cloning_jobs__job_id_regenerate_post
      response = @conn.post("/api/v1/voice-cloning/jobs/{job_id}/regenerate")
      JSON.parse(response.body)
    end



    # POST /api/v1/user-voices/upload
    # @return [Hash]
    def api_v1_user_voices_upload_post
      response = @conn.post("/api/v1/user-voices/upload")
      JSON.parse(response.body)
    end



    # POST /api/v1/user-voices/save-from-job/{job_id}
    # @return [Hash]
    def api_v1_user_voices_save_from_job__job_id_post
      response = @conn.post("/api/v1/user-voices/save-from-job/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/user-voices
    # @return [Hash]
    def api_v1_user_voices_get
      response = @conn.get("/api/v1/user-voices")
      JSON.parse(response.body)
    end



    # GET /api/v1/user-voices/{voice_id}
    # @return [Hash]
    def api_v1_user_voices__voice_id_get
      response = @conn.get("/api/v1/user-voices/{voice_id}")
      JSON.parse(response.body)
    end

    # PATCH /api/v1/user-voices/{voice_id}
    # @return [Hash]
    def api_v1_user_voices__voice_id_patch
      response = @conn.patch("/api/v1/user-voices/{voice_id}")
      JSON.parse(response.body)
    end

    # DELETE /api/v1/user-voices/{voice_id}
    # @return [Hash]
    def api_v1_user_voices__voice_id_delete
      response = @conn.delete("/api/v1/user-voices/{voice_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/user-voices/{voice_id}/download
    # @return [Hash]
    def api_v1_user_voices__voice_id_download_get
      response = @conn.get("/api/v1/user-voices/{voice_id}/download")
      JSON.parse(response.body)
    end



    # POST /api/v1/dev/preprocess
    # @return [Hash]
    def api_v1_dev_preprocess_post
      response = @conn.post("/api/v1/dev/preprocess")
      JSON.parse(response.body)
    end



    # POST /api/v1/dev/voice-clone/create
    # @return [Hash]
    def api_v1_dev_voice_clone_create_post
      response = @conn.post("/api/v1/dev/voice-clone/create")
      JSON.parse(response.body)
    end



    # GET /api/v1/dev/voice-clone/status/{job_id}
    # @return [Hash]
    def api_v1_dev_voice_clone_status__job_id_get
      response = @conn.get("/api/v1/dev/voice-clone/status/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/dev/voice-clone/result/{job_id}
    # @return [Hash]
    def api_v1_dev_voice_clone_result__job_id_get
      response = @conn.get("/api/v1/dev/voice-clone/result/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/dev/status
    # @return [Hash]
    def api_v1_dev_status_get
      response = @conn.get("/api/v1/dev/status")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-creator/languages
    # @return [Hash]
    def api_v1_voice_creator_languages_get
      response = @conn.get("/api/v1/voice-creator/languages")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-creator/voices
    # @return [Hash]
    def api_v1_voice_creator_voices_get
      response = @conn.get("/api/v1/voice-creator/voices")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-creator/voices/{voice_id}/promo
    # @return [Hash]
    def api_v1_voice_creator_voices__voice_id_promo_get
      response = @conn.get("/api/v1/voice-creator/voices/{voice_id}/promo")
      JSON.parse(response.body)
    end



    # POST /api/v1/voice-creator/synthesize
    # @return [Hash]
    def api_v1_voice_creator_synthesize_post
      response = @conn.post("/api/v1/voice-creator/synthesize")
      JSON.parse(response.body)
    end



    # GET /api/v1/voice-creator/health
    # @return [Hash]
    def api_v1_voice_creator_health_get
      response = @conn.get("/api/v1/voice-creator/health")
      JSON.parse(response.body)
    end



    # POST /api/v1/dubber/analyze
    # @return [Hash]
    def api_v1_dubber_analyze_post
      response = @conn.post("/api/v1/dubber/analyze")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/analyze/{analyze_id}
    # @return [Hash]
    def api_v1_dubber_analyze__analyze_id_get
      response = @conn.get("/api/v1/dubber/analyze/{analyze_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample
    # @return [Hash]
    def api_v1_dubber_analyze__analyze_id_speakers__label_sample_get
      response = @conn.get("/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample")
      JSON.parse(response.body)
    end



    # POST /api/v1/dubber/analyze/{analyze_id}/translate
    # @return [Hash]
    def api_v1_dubber_analyze__analyze_id_translate_post
      response = @conn.post("/api/v1/dubber/analyze/{analyze_id}/translate")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/translate/{translate_id}
    # @return [Hash]
    def api_v1_dubber_translate__translate_id_get
      response = @conn.get("/api/v1/dubber/translate/{translate_id}")
      JSON.parse(response.body)
    end



    # POST /api/v1/dubber/jobs
    # @return [Hash]
    def api_v1_dubber_jobs_post
      response = @conn.post("/api/v1/dubber/jobs")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/jobs/{job_id}
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_get
      response = @conn.get("/api/v1/dubber/jobs/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/jobs/{job_id}/result
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_result_get
      response = @conn.get("/api/v1/dubber/jobs/{job_id}/result")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/jobs/{job_id}/original
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_original_get
      response = @conn.get("/api/v1/dubber/jobs/{job_id}/original")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/jobs/{job_id}/segments
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_segments_get
      response = @conn.get("/api/v1/dubber/jobs/{job_id}/segments")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/jobs/{job_id}/segments/{index}/audio
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_segments__index_audio_get
      response = @conn.get("/api/v1/dubber/jobs/{job_id}/segments/{index}/audio")
      JSON.parse(response.body)
    end



    # POST /api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_segments__index_regenerate_post
      response = @conn.post("/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/jobs/{job_id}/waveform
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_waveform_get
      response = @conn.get("/api/v1/dubber/jobs/{job_id}/waveform")
      JSON.parse(response.body)
    end



    # POST /api/v1/dubber/jobs/{job_id}/studio-export
    # @return [Hash]
    def api_v1_dubber_jobs__job_id_studio_export_post
      response = @conn.post("/api/v1/dubber/jobs/{job_id}/studio-export")
      JSON.parse(response.body)
    end



    # POST /api/v1/dubber/subtitle/create
    # @return [Hash]
    def api_v1_dubber_subtitle_create_post
      response = @conn.post("/api/v1/dubber/subtitle/create")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/subtitle/{job_id}
    # @return [Hash]
    def api_v1_dubber_subtitle__job_id_get
      response = @conn.get("/api/v1/dubber/subtitle/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/subtitle/{job_id}/srt
    # @return [Hash]
    def api_v1_dubber_subtitle__job_id_srt_get
      response = @conn.get("/api/v1/dubber/subtitle/{job_id}/srt")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/subtitle/{job_id}/vtt
    # @return [Hash]
    def api_v1_dubber_subtitle__job_id_vtt_get
      response = @conn.get("/api/v1/dubber/subtitle/{job_id}/vtt")
      JSON.parse(response.body)
    end



    # GET /api/v1/dubber/subtitle/{job_id}/video
    # @return [Hash]
    def api_v1_dubber_subtitle__job_id_video_get
      response = @conn.get("/api/v1/dubber/subtitle/{job_id}/video")
      JSON.parse(response.body)
    end



    # POST /api/v1/chatbot/sessions
    # @return [Hash]
    def api_v1_chatbot_sessions_post
      response = @conn.post("/api/v1/chatbot/sessions")
      JSON.parse(response.body)
    end



    # GET /api/v1/chatbot/sessions/{session_id}
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_get
      response = @conn.get("/api/v1/chatbot/sessions/{session_id}")
      JSON.parse(response.body)
    end



    # POST /api/v1/chatbot/sessions/{session_id}/media
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_media_post
      response = @conn.post("/api/v1/chatbot/sessions/{session_id}/media")
      JSON.parse(response.body)
    end

    # GET /api/v1/chatbot/sessions/{session_id}/media
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_media_get
      response = @conn.get("/api/v1/chatbot/sessions/{session_id}/media")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/chatbot/sessions/{session_id}/media/{media_id}
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_media__media_id_delete
      response = @conn.delete("/api/v1/chatbot/sessions/{session_id}/media/{media_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/chatbot/sessions/{session_id}/preview
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_preview_get
      response = @conn.get("/api/v1/chatbot/sessions/{session_id}/preview")
      JSON.parse(response.body)
    end



    # POST /api/v1/chatbot/sessions/{session_id}/cancel
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_cancel_post
      response = @conn.post("/api/v1/chatbot/sessions/{session_id}/cancel")
      JSON.parse(response.body)
    end



    # POST /api/v1/chatbot/sessions/{session_id}/clear
    # @return [Hash]
    def api_v1_chatbot_sessions__session_id_clear_post
      response = @conn.post("/api/v1/chatbot/sessions/{session_id}/clear")
      JSON.parse(response.body)
    end



    # GET /api/v1/chatbot/meta/tts
    # @return [Hash]
    def api_v1_chatbot_meta_tts_get
      response = @conn.get("/api/v1/chatbot/meta/tts")
      JSON.parse(response.body)
    end



    # GET /api/v1/chatbot/meta/ai_transition
    # @return [Hash]
    def api_v1_chatbot_meta_ai_transition_get
      response = @conn.get("/api/v1/chatbot/meta/ai_transition")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/listings
    # @return [Hash]
    def api_v1_customer_marketplace_listings_get
      response = @conn.get("/api/v1/customer/marketplace/listings")
      JSON.parse(response.body)
    end

    # POST /api/v1/customer/marketplace/listings
    # @return [Hash]
    def api_v1_customer_marketplace_listings_post
      response = @conn.post("/api/v1/customer/marketplace/listings")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/listings/mine
    # @return [Hash]
    def api_v1_customer_marketplace_listings_mine_get
      response = @conn.get("/api/v1/customer/marketplace/listings/mine")
      JSON.parse(response.body)
    end



    # DELETE /api/v1/customer/marketplace/listings/{listing_id}
    # @return [Hash]
    def api_v1_customer_marketplace_listings__listing_id_delete
      response = @conn.delete("/api/v1/customer/marketplace/listings/{listing_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/listings/{listing_id}/preview-audio
    # @return [Hash]
    def api_v1_customer_marketplace_listings__listing_id_preview_audio_get
      response = @conn.get("/api/v1/customer/marketplace/listings/{listing_id}/preview-audio")
      JSON.parse(response.body)
    end



    # POST /api/v1/customer/marketplace/offers
    # @return [Hash]
    def api_v1_customer_marketplace_offers_post
      response = @conn.post("/api/v1/customer/marketplace/offers")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/offers/incoming
    # @return [Hash]
    def api_v1_customer_marketplace_offers_incoming_get
      response = @conn.get("/api/v1/customer/marketplace/offers/incoming")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/offers/sent
    # @return [Hash]
    def api_v1_customer_marketplace_offers_sent_get
      response = @conn.get("/api/v1/customer/marketplace/offers/sent")
      JSON.parse(response.body)
    end



    # PATCH /api/v1/customer/marketplace/offers/{offer_id}/respond
    # @return [Hash]
    def api_v1_customer_marketplace_offers__offer_id_respond_patch
      response = @conn.patch("/api/v1/customer/marketplace/offers/{offer_id}/respond")
      JSON.parse(response.body)
    end



    # POST /api/v1/customer/marketplace/consents/{offer_id}/sign
    # @return [Hash]
    def api_v1_customer_marketplace_consents__offer_id_sign_post
      response = @conn.post("/api/v1/customer/marketplace/consents/{offer_id}/sign")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/consents/offer/{offer_id}
    # @return [Hash]
    def api_v1_customer_marketplace_consents_offer__offer_id_get
      response = @conn.get("/api/v1/customer/marketplace/consents/offer/{offer_id}")
      JSON.parse(response.body)
    end



    # GET /api/v1/customer/marketplace/consents/{consent_id}/pdf
    # @return [Hash]
    def api_v1_customer_marketplace_consents__consent_id_pdf_get
      response = @conn.get("/api/v1/customer/marketplace/consents/{consent_id}/pdf")
      JSON.parse(response.body)
    end



    # POST /api/v1/lead/submit
    # @return [Hash]
    def api_v1_lead_submit_post
      response = @conn.post("/api/v1/lead/submit")
      JSON.parse(response.body)
    end



    # POST /api/sdk/v1/voice-cloning/clone
    # @return [Hash]
    def api_sdk_v1_voice_cloning_clone_post
      response = @conn.post("/api/sdk/v1/voice-cloning/clone")
      JSON.parse(response.body)
    end



    # GET /api/sdk/v1/voice-cloning/jobs/{job_id}
    # @return [Hash]
    def api_sdk_v1_voice_cloning_jobs__job_id_get
      response = @conn.get("/api/sdk/v1/voice-cloning/jobs/{job_id}")
      JSON.parse(response.body)
    end



    # GET /api/sdk/v1/voice-cloning/jobs/{job_id}/download
    # @return [Hash]
    def api_sdk_v1_voice_cloning_jobs__job_id_download_get
      response = @conn.get("/api/sdk/v1/voice-cloning/jobs/{job_id}/download")
      JSON.parse(response.body)
    end



    # GET /api/sdk/v1/voice-cloning/usage
    # @return [Hash]
    def api_sdk_v1_voice_cloning_usage_get
      response = @conn.get("/api/sdk/v1/voice-cloning/usage")
      JSON.parse(response.body)
    end


  end
end