/**
 * Auto-generated TypeScript client with Zod validation
 */
import { z, ZodSchema } from 'zod';

interface RequestConfig {
  headers?: Record<string, string>;
  params?: Record<string, any>;
  data?: Record<string, any>;
}

export class BeVyonicaComClient {
  private baseUrl: string;
  private apiKey?: string;

  constructor(baseUrl: string, apiKey?: string) {
    this.baseUrl = baseUrl;
    this.apiKey = apiKey;
  }

  private getHeaders(): Record<string, string> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
    };

    if (this.apiKey) {
      headers['Authorization'] = `Bearer ${this.apiKey}`;
    }

    return headers;
  }

  private async request<T>(
    method: string,
    endpoint: string,
    schema?: ZodSchema<T>,
    config?: RequestConfig
  ): Promise<T | any> {
    const url = `${this.baseUrl}${endpoint}`;
    const options: RequestInit = {
      method,
      headers: this.getHeaders(),
    };

    if (config?.data) {
      options.body = JSON.stringify(config.data);
    }

    const response = await fetch(url, options);
    if (!response.ok) {
      throw new Error(`API Error: ${response.statusText}`);
    }

    const text = await response.text();
    const data = text ? JSON.parse(text) : null;

    if (schema) {
      try {
        return schema.parse(data);
      } catch (error) {
        throw new Error(`Response validation failed: ${error}`);
      }
    }

    return data;
  }


  async health(): Promise<any> {
    return this.request('GET', '/health');
  }


  async api_v1_auth_register_actor(): Promise<any> {
    return this.request('GET', '/api/v1/auth/register/actor');
  }


  async api_v1_auth_register_superadmin(): Promise<any> {
    return this.request('GET', '/api/v1/auth/register/superadmin');
  }


  async api_v1_auth_register_customer(): Promise<any> {
    return this.request('GET', '/api/v1/auth/register/customer');
  }


  async api_v1_auth_login(): Promise<any> {
    return this.request('GET', '/api/v1/auth/login');
  }


  async api_v1_auth_forgot_password(): Promise<any> {
    return this.request('GET', '/api/v1/auth/forgot-password');
  }


  async api_v1_auth_reset_password(): Promise<any> {
    return this.request('GET', '/api/v1/auth/reset-password');
  }


  async api_v1_auth_force_change_password(): Promise<any> {
    return this.request('GET', '/api/v1/auth/force-change-password');
  }


  async api_v1_auth_verify_email(): Promise<any> {
    return this.request('GET', '/api/v1/auth/verify-email');
  }


  async api_v1_auth_refresh(): Promise<any> {
    return this.request('GET', '/api/v1/auth/refresh');
  }


  async api_v1_profile_me(): Promise<any> {
    return this.request('GET', '/api/v1/profile/me');
  }


  async api_v1_profile_change_password(): Promise<any> {
    return this.request('GET', '/api/v1/profile/change-password');
  }


  async api_v1_profile_avatar(): Promise<any> {
    return this.request('GET', '/api/v1/profile/avatar');
  }


  async api_v1_profile_avatar__user_id(): Promise<any> {
    return this.request('GET', '/api/v1/profile/avatar/{user_id}');
  }


  async api_v1_agency_register(): Promise<any> {
    return this.request('GET', '/api/v1/agency/register');
  }


  async api_v1_agency__studio_id(): Promise<any> {
    return this.request('GET', '/api/v1/agency/{studio_id}');
  }


  async api_v1_agency_staff(): Promise<any> {
    return this.request('GET', '/api/v1/agency/staff');
  }


  async api_v1_agency_staff__member_id(): Promise<any> {
    return this.request('GET', '/api/v1/agency/staff/{member_id}');
  }


  async api_v1_agency_staff__member_id_deactivate(): Promise<any> {
    return this.request('GET', '/api/v1/agency/staff/{member_id}/deactivate');
  }


  async api_v1_agency_staff__member_id_activate(): Promise<any> {
    return this.request('GET', '/api/v1/agency/staff/{member_id}/activate');
  }


  async api_v1_agency_staff__member_id_role(): Promise<any> {
    return this.request('GET', '/api/v1/agency/staff/{member_id}/role');
  }


  async api_v1_agency_invitations(): Promise<any> {
    return this.request('GET', '/api/v1/agency/invitations');
  }


  async api_v1_agency_invitations__invitation_id_resend(): Promise<any> {
    return this.request('GET', '/api/v1/agency/invitations/{invitation_id}/resend');
  }


  async api_v1_agency_invitations__invitation_id(): Promise<any> {
    return this.request('GET', '/api/v1/agency/invitations/{invitation_id}');
  }


  async api_v1_subscriptions_packages(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/packages');
  }


  async api_v1_subscriptions_packages__package_id(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/packages/{package_id}');
  }


  async api_v1_subscriptions_packages_all_admin(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/packages/all/admin');
  }


  async api_v1_subscriptions_packages__package_id_activate(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/packages/{package_id}/activate');
  }


  async api_v1_subscriptions_packages__package_id_deactivate(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/packages/{package_id}/deactivate');
  }


  async api_v1_subscriptions_studio_upgrade(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/upgrade');
  }


  async api_v1_subscriptions_studio_downgrade(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/downgrade');
  }


  async api_v1_subscriptions_studio_downgrade_cancel(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/downgrade/cancel');
  }


  async api_v1_subscriptions_studio_cancel(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/cancel');
  }


  async api_v1_subscriptions_studio_history(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/history');
  }


  async api_v1_subscriptions_studio_current(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/current');
  }


  async api_v1_subscriptions_studio_portal(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio/portal');
  }


  async api_v1_subscriptions_studio(): Promise<any> {
    return this.request('GET', '/api/v1/subscriptions/studio');
  }


  async api_v1_notifications(): Promise<any> {
    return this.request('GET', '/api/v1/notifications');
  }


  async api_v1_notifications_unread_count(): Promise<any> {
    return this.request('GET', '/api/v1/notifications/unread-count');
  }


  async api_v1_notifications__notification_id_read(): Promise<any> {
    return this.request('GET', '/api/v1/notifications/{notification_id}/read');
  }


  async api_v1_notifications_read_all(): Promise<any> {
    return this.request('GET', '/api/v1/notifications/read-all');
  }


  async api_v1_notifications__notification_id(): Promise<any> {
    return this.request('GET', '/api/v1/notifications/{notification_id}');
  }


  async api_v1_notifications_stream(): Promise<any> {
    return this.request('GET', '/api/v1/notifications/stream');
  }


  async api_v1_notifications_test_trigger(): Promise<any> {
    return this.request('GET', '/api/v1/notifications/test/trigger');
  }


  async api_v1_projects(): Promise<any> {
    return this.request('GET', '/api/v1/projects');
  }


  async api_v1_projects__project_id(): Promise<any> {
    return this.request('GET', '/api/v1/projects/{project_id}');
  }


  async api_v1_projects__project_id_invite_actor(): Promise<any> {
    return this.request('GET', '/api/v1/projects/{project_id}/invite-actor');
  }


  async api_v1_projects_invitations__invitation_id_accept(): Promise<any> {
    return this.request('GET', '/api/v1/projects/invitations/{invitation_id}/accept');
  }


  async api_v1_projects_invitations__invitation_id_reject(): Promise<any> {
    return this.request('GET', '/api/v1/projects/invitations/{invitation_id}/reject');
  }


  async api_v1_projects__project_id_actors(): Promise<any> {
    return this.request('GET', '/api/v1/projects/{project_id}/actors');
  }


  async api_v1_projects_invitations_my_invitations(): Promise<any> {
    return this.request('GET', '/api/v1/projects/invitations/my-invitations');
  }


  async api_v1_projects__project_id_consent_request(): Promise<any> {
    return this.request('GET', '/api/v1/projects/{project_id}/consent-request');
  }


  async api_v1_projects__project_id_consents(): Promise<any> {
    return this.request('GET', '/api/v1/projects/{project_id}/consents');
  }


  async api_v1_projects_consents__consent_id_approve(): Promise<any> {
    return this.request('GET', '/api/v1/projects/consents/{consent_id}/approve');
  }


  async api_v1_projects_consents__consent_id_reject(): Promise<any> {
    return this.request('GET', '/api/v1/projects/consents/{consent_id}/reject');
  }


  async api_v1_contracts_voice_rights_upload(): Promise<any> {
    return this.request('GET', '/api/v1/contracts/voice-rights/upload');
  }


  async api_v1_contracts_nda_upload(): Promise<any> {
    return this.request('GET', '/api/v1/contracts/nda/upload');
  }


  async api_v1_actors_search(): Promise<any> {
    return this.request('GET', '/api/v1/actors/search');
  }


  async api_v1_webhooks_stripe(): Promise<any> {
    return this.request('GET', '/api/v1/webhooks/stripe');
  }


  async api_v1_payments_projects(): Promise<any> {
    return this.request('GET', '/api/v1/payments/projects');
  }


  async api_v1_payments_projects__payment_id(): Promise<any> {
    return this.request('GET', '/api/v1/payments/projects/{payment_id}');
  }


  async api_v1_payments_projects_by_project__project_id(): Promise<any> {
    return this.request('GET', '/api/v1/payments/projects/by-project/{project_id}');
  }


  async api_v1_payments_fee_breakdown(): Promise<any> {
    return this.request('GET', '/api/v1/payments/fee-breakdown');
  }


  async api_v1_payments_payouts(): Promise<any> {
    return this.request('GET', '/api/v1/payments/payouts');
  }


  async api_v1_payments_payouts_execute(): Promise<any> {
    return this.request('GET', '/api/v1/payments/payouts/execute');
  }


  async api_v1_payments_payouts__payout_id(): Promise<any> {
    return this.request('GET', '/api/v1/payments/payouts/{payout_id}');
  }


  async api_v1_payments_payouts_pending_list(): Promise<any> {
    return this.request('GET', '/api/v1/payments/payouts/pending/list');
  }


  async api_v1_customer_subscription(): Promise<any> {
    return this.request('GET', '/api/v1/customer/subscription');
  }


  async api_v1_customer_subscription_history(): Promise<any> {
    return this.request('GET', '/api/v1/customer/subscription/history');
  }


  async api_v1_customer_subscription_status(): Promise<any> {
    return this.request('GET', '/api/v1/customer/subscription/status');
  }


  async api_v1_customer_subscription_portal(): Promise<any> {
    return this.request('GET', '/api/v1/customer/subscription/portal');
  }


  async api_v1_voice_cloning_clone(): Promise<any> {
    return this.request('GET', '/api/v1/voice-cloning/clone');
  }


  async api_v1_voice_cloning_quota(): Promise<any> {
    return this.request('GET', '/api/v1/voice-cloning/quota');
  }


  async api_v1_voice_cloning_jobs(): Promise<any> {
    return this.request('GET', '/api/v1/voice-cloning/jobs');
  }


  async api_v1_voice_cloning_jobs__job_id(): Promise<any> {
    return this.request('GET', '/api/v1/voice-cloning/jobs/{job_id}');
  }


  async api_v1_voice_cloning_jobs__job_id_download(): Promise<any> {
    return this.request('GET', '/api/v1/voice-cloning/jobs/{job_id}/download');
  }


  async api_v1_voice_cloning_jobs__job_id_regenerate(): Promise<any> {
    return this.request('GET', '/api/v1/voice-cloning/jobs/{job_id}/regenerate');
  }


  async api_v1_user_voices_upload(): Promise<any> {
    return this.request('GET', '/api/v1/user-voices/upload');
  }


  async api_v1_user_voices_save_from_job__job_id(): Promise<any> {
    return this.request('GET', '/api/v1/user-voices/save-from-job/{job_id}');
  }


  async api_v1_user_voices(): Promise<any> {
    return this.request('GET', '/api/v1/user-voices');
  }


  async api_v1_user_voices__voice_id(): Promise<any> {
    return this.request('GET', '/api/v1/user-voices/{voice_id}');
  }


  async api_v1_user_voices__voice_id_download(): Promise<any> {
    return this.request('GET', '/api/v1/user-voices/{voice_id}/download');
  }


  async api_v1_dev_preprocess(): Promise<any> {
    return this.request('GET', '/api/v1/dev/preprocess');
  }


  async api_v1_dev_voice_clone_create(): Promise<any> {
    return this.request('GET', '/api/v1/dev/voice-clone/create');
  }


  async api_v1_dev_voice_clone_status__job_id(): Promise<any> {
    return this.request('GET', '/api/v1/dev/voice-clone/status/{job_id}');
  }


  async api_v1_dev_voice_clone_result__job_id(): Promise<any> {
    return this.request('GET', '/api/v1/dev/voice-clone/result/{job_id}');
  }


  async api_v1_dev_status(): Promise<any> {
    return this.request('GET', '/api/v1/dev/status');
  }


  async api_v1_voice_creator_languages(): Promise<any> {
    return this.request('GET', '/api/v1/voice-creator/languages');
  }


  async api_v1_voice_creator_voices(): Promise<any> {
    return this.request('GET', '/api/v1/voice-creator/voices');
  }


  async api_v1_voice_creator_voices__voice_id_promo(): Promise<any> {
    return this.request('GET', '/api/v1/voice-creator/voices/{voice_id}/promo');
  }


  async api_v1_voice_creator_synthesize(): Promise<any> {
    return this.request('GET', '/api/v1/voice-creator/synthesize');
  }


  async api_v1_voice_creator_health(): Promise<any> {
    return this.request('GET', '/api/v1/voice-creator/health');
  }


  async api_v1_dubber_analyze(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/analyze');
  }


  async api_v1_dubber_analyze__analyze_id(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/analyze/{analyze_id}');
  }


  async api_v1_dubber_analyze__analyze_id_speakers__label_sample(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample');
  }


  async api_v1_dubber_analyze__analyze_id_translate(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/analyze/{analyze_id}/translate');
  }


  async api_v1_dubber_translate__translate_id(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/translate/{translate_id}');
  }


  async api_v1_dubber_jobs(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs');
  }


  async api_v1_dubber_jobs__job_id(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}');
  }


  async api_v1_dubber_jobs__job_id_result(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/result');
  }


  async api_v1_dubber_jobs__job_id_original(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/original');
  }


  async api_v1_dubber_jobs__job_id_segments(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/segments');
  }


  async api_v1_dubber_jobs__job_id_segments__index_audio(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/segments/{index}/audio');
  }


  async api_v1_dubber_jobs__job_id_segments__index_regenerate(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate');
  }


  async api_v1_dubber_jobs__job_id_waveform(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/waveform');
  }


  async api_v1_dubber_jobs__job_id_studio_export(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/jobs/{job_id}/studio-export');
  }


  async api_v1_dubber_subtitle_create(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/subtitle/create');
  }


  async api_v1_dubber_subtitle__job_id(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/subtitle/{job_id}');
  }


  async api_v1_dubber_subtitle__job_id_srt(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/subtitle/{job_id}/srt');
  }


  async api_v1_dubber_subtitle__job_id_vtt(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/subtitle/{job_id}/vtt');
  }


  async api_v1_dubber_subtitle__job_id_video(): Promise<any> {
    return this.request('GET', '/api/v1/dubber/subtitle/{job_id}/video');
  }


  async api_v1_chatbot_sessions(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions');
  }


  async api_v1_chatbot_sessions__session_id(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions/{session_id}');
  }


  async api_v1_chatbot_sessions__session_id_media(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions/{session_id}/media');
  }


  async api_v1_chatbot_sessions__session_id_media__media_id(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions/{session_id}/media/{media_id}');
  }


  async api_v1_chatbot_sessions__session_id_preview(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions/{session_id}/preview');
  }


  async api_v1_chatbot_sessions__session_id_cancel(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions/{session_id}/cancel');
  }


  async api_v1_chatbot_sessions__session_id_clear(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/sessions/{session_id}/clear');
  }


  async api_v1_chatbot_meta_tts(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/meta/tts');
  }


  async api_v1_chatbot_meta_ai_transition(): Promise<any> {
    return this.request('GET', '/api/v1/chatbot/meta/ai_transition');
  }


  async api_v1_customer_marketplace_listings(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/listings');
  }


  async api_v1_customer_marketplace_listings_mine(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/listings/mine');
  }


  async api_v1_customer_marketplace_listings__listing_id(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/listings/{listing_id}');
  }


  async api_v1_customer_marketplace_listings__listing_id_preview_audio(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/listings/{listing_id}/preview-audio');
  }


  async api_v1_customer_marketplace_offers(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/offers');
  }


  async api_v1_customer_marketplace_offers_incoming(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/offers/incoming');
  }


  async api_v1_customer_marketplace_offers_sent(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/offers/sent');
  }


  async api_v1_customer_marketplace_offers__offer_id_respond(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/offers/{offer_id}/respond');
  }


  async api_v1_customer_marketplace_consents__offer_id_sign(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/consents/{offer_id}/sign');
  }


  async api_v1_customer_marketplace_consents_offer__offer_id(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/consents/offer/{offer_id}');
  }


  async api_v1_customer_marketplace_consents__consent_id_pdf(): Promise<any> {
    return this.request('GET', '/api/v1/customer/marketplace/consents/{consent_id}/pdf');
  }


  async api_v1_lead_submit(): Promise<any> {
    return this.request('GET', '/api/v1/lead/submit');
  }


  async api_sdk_v1_voice_cloning_clone(): Promise<any> {
    return this.request('GET', '/api/sdk/v1/voice-cloning/clone');
  }


  async api_sdk_v1_voice_cloning_jobs__job_id(): Promise<any> {
    return this.request('GET', '/api/sdk/v1/voice-cloning/jobs/{job_id}');
  }


  async api_sdk_v1_voice_cloning_jobs__job_id_download(): Promise<any> {
    return this.request('GET', '/api/sdk/v1/voice-cloning/jobs/{job_id}/download');
  }


  async api_sdk_v1_voice_cloning_usage(): Promise<any> {
    return this.request('GET', '/api/sdk/v1/voice-cloning/usage');
  }


}