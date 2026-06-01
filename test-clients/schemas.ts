/**
 * Auto-generated Zod schemas for validation
 */
import { z } from 'zod';


// Schemas for /health



export const HealthSchema = z.object({

  status: z.string(),

});

export type Health = z.infer<typeof HealthSchema>;




// Schemas for /api/v1/auth/register/actor



export const ApiV1AuthRegisterActorSchema = z.object({

});

export type ApiV1AuthRegisterActor = z.infer<typeof ApiV1AuthRegisterActorSchema>;




// Schemas for /api/v1/auth/register/superadmin



export const ApiV1AuthRegisterSuperadminSchema = z.object({

});

export type ApiV1AuthRegisterSuperadmin = z.infer<typeof ApiV1AuthRegisterSuperadminSchema>;




// Schemas for /api/v1/auth/register/customer



export const ApiV1AuthRegisterCustomerSchema = z.object({

});

export type ApiV1AuthRegisterCustomer = z.infer<typeof ApiV1AuthRegisterCustomerSchema>;




// Schemas for /api/v1/auth/login



export const ApiV1AuthLoginSchema = z.object({

});

export type ApiV1AuthLogin = z.infer<typeof ApiV1AuthLoginSchema>;




// Schemas for /api/v1/auth/forgot-password



export const ApiV1AuthForgotPasswordSchema = z.object({

});

export type ApiV1AuthForgotPassword = z.infer<typeof ApiV1AuthForgotPasswordSchema>;




// Schemas for /api/v1/auth/reset-password



export const ApiV1AuthResetPasswordSchema = z.object({

});

export type ApiV1AuthResetPassword = z.infer<typeof ApiV1AuthResetPasswordSchema>;




// Schemas for /api/v1/auth/force-change-password



export const ApiV1AuthForceChangePasswordSchema = z.object({

});

export type ApiV1AuthForceChangePassword = z.infer<typeof ApiV1AuthForceChangePasswordSchema>;




// Schemas for /api/v1/auth/verify-email



export const ApiV1AuthVerifyEmailSchema = z.object({

});

export type ApiV1AuthVerifyEmail = z.infer<typeof ApiV1AuthVerifyEmailSchema>;




// Schemas for /api/v1/auth/refresh



export const ApiV1AuthRefreshSchema = z.object({

});

export type ApiV1AuthRefresh = z.infer<typeof ApiV1AuthRefreshSchema>;




// Schemas for /api/v1/profile/me



export const ApiV1ProfileMeSchema = z.object({

});

export type ApiV1ProfileMe = z.infer<typeof ApiV1ProfileMeSchema>;





export const ApiV1ProfileMeSchema = z.object({

});

export type ApiV1ProfileMe = z.infer<typeof ApiV1ProfileMeSchema>;




// Schemas for /api/v1/profile/change-password



export const ApiV1ProfileChangePasswordSchema = z.object({

});

export type ApiV1ProfileChangePassword = z.infer<typeof ApiV1ProfileChangePasswordSchema>;




// Schemas for /api/v1/profile/avatar



export const ApiV1ProfileAvatarSchema = z.object({

});

export type ApiV1ProfileAvatar = z.infer<typeof ApiV1ProfileAvatarSchema>;




// Schemas for /api/v1/profile/avatar/{user_id}



export const ApiV1ProfileAvatar{userId}Schema = z.object({

});

export type ApiV1ProfileAvatar{userId} = z.infer<typeof ApiV1ProfileAvatar{userId}Schema>;




// Schemas for /api/v1/agency/register



export const ApiV1AgencyRegisterSchema = z.object({

});

export type ApiV1AgencyRegister = z.infer<typeof ApiV1AgencyRegisterSchema>;




// Schemas for /api/v1/agency/{studio_id}



export const ApiV1Agency{studioId}Schema = z.object({

});

export type ApiV1Agency{studioId} = z.infer<typeof ApiV1Agency{studioId}Schema>;




// Schemas for /api/v1/agency/staff



export const ApiV1AgencyStaffSchema = z.object({

});

export type ApiV1AgencyStaff = z.infer<typeof ApiV1AgencyStaffSchema>;





export const ApiV1AgencyStaffSchema = z.object({

});

export type ApiV1AgencyStaff = z.infer<typeof ApiV1AgencyStaffSchema>;




// Schemas for /api/v1/agency/staff/{member_id}



export const ApiV1AgencyStaff{memberId}Schema = z.object({

});

export type ApiV1AgencyStaff{memberId} = z.infer<typeof ApiV1AgencyStaff{memberId}Schema>;




// Schemas for /api/v1/agency/staff/{member_id}/deactivate



export const ApiV1AgencyStaff{memberId}DeactivateSchema = z.object({

});

export type ApiV1AgencyStaff{memberId}Deactivate = z.infer<typeof ApiV1AgencyStaff{memberId}DeactivateSchema>;




// Schemas for /api/v1/agency/staff/{member_id}/activate



export const ApiV1AgencyStaff{memberId}ActivateSchema = z.object({

});

export type ApiV1AgencyStaff{memberId}Activate = z.infer<typeof ApiV1AgencyStaff{memberId}ActivateSchema>;




// Schemas for /api/v1/agency/staff/{member_id}/role



export const ApiV1AgencyStaff{memberId}RoleSchema = z.object({

});

export type ApiV1AgencyStaff{memberId}Role = z.infer<typeof ApiV1AgencyStaff{memberId}RoleSchema>;




// Schemas for /api/v1/agency/invitations



export const ApiV1AgencyInvitationsSchema = z.object({

});

export type ApiV1AgencyInvitations = z.infer<typeof ApiV1AgencyInvitationsSchema>;





export const ApiV1AgencyInvitationsSchema = z.object({

});

export type ApiV1AgencyInvitations = z.infer<typeof ApiV1AgencyInvitationsSchema>;




// Schemas for /api/v1/agency/invitations/{invitation_id}/resend



export const ApiV1AgencyInvitations{invitationId}ResendSchema = z.object({

});

export type ApiV1AgencyInvitations{invitationId}Resend = z.infer<typeof ApiV1AgencyInvitations{invitationId}ResendSchema>;




// Schemas for /api/v1/agency/invitations/{invitation_id}



export const ApiV1AgencyInvitations{invitationId}Schema = z.object({

});

export type ApiV1AgencyInvitations{invitationId} = z.infer<typeof ApiV1AgencyInvitations{invitationId}Schema>;




// Schemas for /api/v1/subscriptions/packages



export const ApiV1SubscriptionsPackagesSchema = z.object({

});

export type ApiV1SubscriptionsPackages = z.infer<typeof ApiV1SubscriptionsPackagesSchema>;





export const ApiV1SubscriptionsPackagesSchema = z.object({

});

export type ApiV1SubscriptionsPackages = z.infer<typeof ApiV1SubscriptionsPackagesSchema>;




// Schemas for /api/v1/subscriptions/packages/{package_id}



export const ApiV1SubscriptionsPackages{packageId}Schema = z.object({

});

export type ApiV1SubscriptionsPackages{packageId} = z.infer<typeof ApiV1SubscriptionsPackages{packageId}Schema>;





export const ApiV1SubscriptionsPackages{packageId}Schema = z.object({

});

export type ApiV1SubscriptionsPackages{packageId} = z.infer<typeof ApiV1SubscriptionsPackages{packageId}Schema>;





export const ApiV1SubscriptionsPackages{packageId}Schema = z.object({

});

export type ApiV1SubscriptionsPackages{packageId} = z.infer<typeof ApiV1SubscriptionsPackages{packageId}Schema>;




// Schemas for /api/v1/subscriptions/packages/all/admin



export const ApiV1SubscriptionsPackagesAllAdminSchema = z.object({

});

export type ApiV1SubscriptionsPackagesAllAdmin = z.infer<typeof ApiV1SubscriptionsPackagesAllAdminSchema>;




// Schemas for /api/v1/subscriptions/packages/{package_id}/activate



export const ApiV1SubscriptionsPackages{packageId}ActivateSchema = z.object({

});

export type ApiV1SubscriptionsPackages{packageId}Activate = z.infer<typeof ApiV1SubscriptionsPackages{packageId}ActivateSchema>;




// Schemas for /api/v1/subscriptions/packages/{package_id}/deactivate



export const ApiV1SubscriptionsPackages{packageId}DeactivateSchema = z.object({

});

export type ApiV1SubscriptionsPackages{packageId}Deactivate = z.infer<typeof ApiV1SubscriptionsPackages{packageId}DeactivateSchema>;




// Schemas for /api/v1/subscriptions/studio/upgrade



export const ApiV1SubscriptionsStudioUpgradeSchema = z.object({

});

export type ApiV1SubscriptionsStudioUpgrade = z.infer<typeof ApiV1SubscriptionsStudioUpgradeSchema>;




// Schemas for /api/v1/subscriptions/studio/downgrade



export const ApiV1SubscriptionsStudioDowngradeSchema = z.object({

});

export type ApiV1SubscriptionsStudioDowngrade = z.infer<typeof ApiV1SubscriptionsStudioDowngradeSchema>;




// Schemas for /api/v1/subscriptions/studio/downgrade/cancel



export const ApiV1SubscriptionsStudioDowngradeCancelSchema = z.object({

});

export type ApiV1SubscriptionsStudioDowngradeCancel = z.infer<typeof ApiV1SubscriptionsStudioDowngradeCancelSchema>;




// Schemas for /api/v1/subscriptions/studio/cancel



export const ApiV1SubscriptionsStudioCancelSchema = z.object({

});

export type ApiV1SubscriptionsStudioCancel = z.infer<typeof ApiV1SubscriptionsStudioCancelSchema>;




// Schemas for /api/v1/subscriptions/studio/history



export const ApiV1SubscriptionsStudioHistorySchema = z.object({

});

export type ApiV1SubscriptionsStudioHistory = z.infer<typeof ApiV1SubscriptionsStudioHistorySchema>;




// Schemas for /api/v1/subscriptions/studio/current



export const ApiV1SubscriptionsStudioCurrentSchema = z.object({

});

export type ApiV1SubscriptionsStudioCurrent = z.infer<typeof ApiV1SubscriptionsStudioCurrentSchema>;




// Schemas for /api/v1/subscriptions/studio/portal



export const ApiV1SubscriptionsStudioPortalSchema = z.object({

});

export type ApiV1SubscriptionsStudioPortal = z.infer<typeof ApiV1SubscriptionsStudioPortalSchema>;




// Schemas for /api/v1/subscriptions/studio



export const ApiV1SubscriptionsStudioSchema = z.object({

});

export type ApiV1SubscriptionsStudio = z.infer<typeof ApiV1SubscriptionsStudioSchema>;




// Schemas for /api/v1/notifications



export const ApiV1NotificationsSchema = z.object({

});

export type ApiV1Notifications = z.infer<typeof ApiV1NotificationsSchema>;





export const ApiV1NotificationsSchema = z.object({

});

export type ApiV1Notifications = z.infer<typeof ApiV1NotificationsSchema>;




// Schemas for /api/v1/notifications/unread-count



export const ApiV1NotificationsUnreadCountSchema = z.object({

});

export type ApiV1NotificationsUnreadCount = z.infer<typeof ApiV1NotificationsUnreadCountSchema>;




// Schemas for /api/v1/notifications/{notification_id}/read



export const ApiV1Notifications{notificationId}ReadSchema = z.object({

});

export type ApiV1Notifications{notificationId}Read = z.infer<typeof ApiV1Notifications{notificationId}ReadSchema>;




// Schemas for /api/v1/notifications/read-all



export const ApiV1NotificationsReadAllSchema = z.object({

});

export type ApiV1NotificationsReadAll = z.infer<typeof ApiV1NotificationsReadAllSchema>;




// Schemas for /api/v1/notifications/{notification_id}



export const ApiV1Notifications{notificationId}Schema = z.object({

});

export type ApiV1Notifications{notificationId} = z.infer<typeof ApiV1Notifications{notificationId}Schema>;




// Schemas for /api/v1/notifications/stream



export const ApiV1NotificationsStreamSchema = z.object({

});

export type ApiV1NotificationsStream = z.infer<typeof ApiV1NotificationsStreamSchema>;




// Schemas for /api/v1/notifications/test/trigger



export const ApiV1NotificationsTestTriggerSchema = z.object({

});

export type ApiV1NotificationsTestTrigger = z.infer<typeof ApiV1NotificationsTestTriggerSchema>;




// Schemas for /api/v1/projects



export const ApiV1ProjectsSchema = z.object({

});

export type ApiV1Projects = z.infer<typeof ApiV1ProjectsSchema>;





export const ApiV1ProjectsSchema = z.object({

});

export type ApiV1Projects = z.infer<typeof ApiV1ProjectsSchema>;




// Schemas for /api/v1/projects/{project_id}



export const ApiV1Projects{projectId}Schema = z.object({

});

export type ApiV1Projects{projectId} = z.infer<typeof ApiV1Projects{projectId}Schema>;





export const ApiV1Projects{projectId}Schema = z.object({

});

export type ApiV1Projects{projectId} = z.infer<typeof ApiV1Projects{projectId}Schema>;





export const ApiV1Projects{projectId}Schema = z.object({

});

export type ApiV1Projects{projectId} = z.infer<typeof ApiV1Projects{projectId}Schema>;




// Schemas for /api/v1/projects/{project_id}/invite-actor



export const ApiV1Projects{projectId}InviteActorSchema = z.object({

});

export type ApiV1Projects{projectId}InviteActor = z.infer<typeof ApiV1Projects{projectId}InviteActorSchema>;




// Schemas for /api/v1/projects/invitations/{invitation_id}/accept



export const ApiV1ProjectsInvitations{invitationId}AcceptSchema = z.object({

});

export type ApiV1ProjectsInvitations{invitationId}Accept = z.infer<typeof ApiV1ProjectsInvitations{invitationId}AcceptSchema>;




// Schemas for /api/v1/projects/invitations/{invitation_id}/reject



export const ApiV1ProjectsInvitations{invitationId}RejectSchema = z.object({

});

export type ApiV1ProjectsInvitations{invitationId}Reject = z.infer<typeof ApiV1ProjectsInvitations{invitationId}RejectSchema>;




// Schemas for /api/v1/projects/{project_id}/actors



export const ApiV1Projects{projectId}ActorsSchema = z.object({

});

export type ApiV1Projects{projectId}Actors = z.infer<typeof ApiV1Projects{projectId}ActorsSchema>;




// Schemas for /api/v1/projects/invitations/my-invitations



export const ApiV1ProjectsInvitationsMyInvitationsSchema = z.object({

});

export type ApiV1ProjectsInvitationsMyInvitations = z.infer<typeof ApiV1ProjectsInvitationsMyInvitationsSchema>;




// Schemas for /api/v1/projects/{project_id}/consent-request



export const ApiV1Projects{projectId}ConsentRequestSchema = z.object({

});

export type ApiV1Projects{projectId}ConsentRequest = z.infer<typeof ApiV1Projects{projectId}ConsentRequestSchema>;




// Schemas for /api/v1/projects/{project_id}/consents



export const ApiV1Projects{projectId}ConsentsSchema = z.object({

});

export type ApiV1Projects{projectId}Consents = z.infer<typeof ApiV1Projects{projectId}ConsentsSchema>;




// Schemas for /api/v1/projects/consents/{consent_id}/approve



export const ApiV1ProjectsConsents{consentId}ApproveSchema = z.object({

});

export type ApiV1ProjectsConsents{consentId}Approve = z.infer<typeof ApiV1ProjectsConsents{consentId}ApproveSchema>;




// Schemas for /api/v1/projects/consents/{consent_id}/reject



export const ApiV1ProjectsConsents{consentId}RejectSchema = z.object({

});

export type ApiV1ProjectsConsents{consentId}Reject = z.infer<typeof ApiV1ProjectsConsents{consentId}RejectSchema>;




// Schemas for /api/v1/contracts/voice-rights/upload



export const ApiV1ContractsVoiceRightsUploadSchema = z.object({

});

export type ApiV1ContractsVoiceRightsUpload = z.infer<typeof ApiV1ContractsVoiceRightsUploadSchema>;




// Schemas for /api/v1/contracts/nda/upload



export const ApiV1ContractsNdaUploadSchema = z.object({

});

export type ApiV1ContractsNdaUpload = z.infer<typeof ApiV1ContractsNdaUploadSchema>;




// Schemas for /api/v1/actors/search



export const ApiV1ActorsSearchSchema = z.object({

});

export type ApiV1ActorsSearch = z.infer<typeof ApiV1ActorsSearchSchema>;




// Schemas for /api/v1/webhooks/stripe



export const ApiV1WebhooksStripeSchema = z.object({

});

export type ApiV1WebhooksStripe = z.infer<typeof ApiV1WebhooksStripeSchema>;




// Schemas for /api/v1/payments/projects



export const ApiV1PaymentsProjectsSchema = z.object({

});

export type ApiV1PaymentsProjects = z.infer<typeof ApiV1PaymentsProjectsSchema>;




// Schemas for /api/v1/payments/projects/{payment_id}



export const ApiV1PaymentsProjects{paymentId}Schema = z.object({

});

export type ApiV1PaymentsProjects{paymentId} = z.infer<typeof ApiV1PaymentsProjects{paymentId}Schema>;




// Schemas for /api/v1/payments/projects/by-project/{project_id}



export const ApiV1PaymentsProjectsByProject{projectId}Schema = z.object({

});

export type ApiV1PaymentsProjectsByProject{projectId} = z.infer<typeof ApiV1PaymentsProjectsByProject{projectId}Schema>;




// Schemas for /api/v1/payments/fee-breakdown



export const ApiV1PaymentsFeeBreakdownSchema = z.object({

});

export type ApiV1PaymentsFeeBreakdown = z.infer<typeof ApiV1PaymentsFeeBreakdownSchema>;




// Schemas for /api/v1/payments/payouts



export const ApiV1PaymentsPayoutsSchema = z.object({

});

export type ApiV1PaymentsPayouts = z.infer<typeof ApiV1PaymentsPayoutsSchema>;




// Schemas for /api/v1/payments/payouts/execute



export const ApiV1PaymentsPayoutsExecuteSchema = z.object({

});

export type ApiV1PaymentsPayoutsExecute = z.infer<typeof ApiV1PaymentsPayoutsExecuteSchema>;




// Schemas for /api/v1/payments/payouts/{payout_id}



export const ApiV1PaymentsPayouts{payoutId}Schema = z.object({

});

export type ApiV1PaymentsPayouts{payoutId} = z.infer<typeof ApiV1PaymentsPayouts{payoutId}Schema>;




// Schemas for /api/v1/payments/payouts/pending/list



export const ApiV1PaymentsPayoutsPendingListSchema = z.object({

});

export type ApiV1PaymentsPayoutsPendingList = z.infer<typeof ApiV1PaymentsPayoutsPendingListSchema>;




// Schemas for /api/v1/customer/subscription



export const ApiV1CustomerSubscriptionSchema = z.object({

});

export type ApiV1CustomerSubscription = z.infer<typeof ApiV1CustomerSubscriptionSchema>;





export const ApiV1CustomerSubscriptionSchema = z.object({

});

export type ApiV1CustomerSubscription = z.infer<typeof ApiV1CustomerSubscriptionSchema>;




// Schemas for /api/v1/customer/subscription/history



export const ApiV1CustomerSubscriptionHistorySchema = z.object({

});

export type ApiV1CustomerSubscriptionHistory = z.infer<typeof ApiV1CustomerSubscriptionHistorySchema>;




// Schemas for /api/v1/customer/subscription/status



export const ApiV1CustomerSubscriptionStatusSchema = z.object({

});

export type ApiV1CustomerSubscriptionStatus = z.infer<typeof ApiV1CustomerSubscriptionStatusSchema>;




// Schemas for /api/v1/customer/subscription/portal



export const ApiV1CustomerSubscriptionPortalSchema = z.object({

});

export type ApiV1CustomerSubscriptionPortal = z.infer<typeof ApiV1CustomerSubscriptionPortalSchema>;




// Schemas for /api/v1/voice-cloning/clone



export const ApiV1VoiceCloningCloneSchema = z.object({

});

export type ApiV1VoiceCloningClone = z.infer<typeof ApiV1VoiceCloningCloneSchema>;




// Schemas for /api/v1/voice-cloning/quota



export const ApiV1VoiceCloningQuotaSchema = z.object({

});

export type ApiV1VoiceCloningQuota = z.infer<typeof ApiV1VoiceCloningQuotaSchema>;




// Schemas for /api/v1/voice-cloning/jobs



export const ApiV1VoiceCloningJobsSchema = z.object({

});

export type ApiV1VoiceCloningJobs = z.infer<typeof ApiV1VoiceCloningJobsSchema>;




// Schemas for /api/v1/voice-cloning/jobs/{job_id}



export const ApiV1VoiceCloningJobs{jobId}Schema = z.object({

});

export type ApiV1VoiceCloningJobs{jobId} = z.infer<typeof ApiV1VoiceCloningJobs{jobId}Schema>;





export const ApiV1VoiceCloningJobs{jobId}Schema = z.object({

});

export type ApiV1VoiceCloningJobs{jobId} = z.infer<typeof ApiV1VoiceCloningJobs{jobId}Schema>;





export const ApiV1VoiceCloningJobs{jobId}Schema = z.object({

});

export type ApiV1VoiceCloningJobs{jobId} = z.infer<typeof ApiV1VoiceCloningJobs{jobId}Schema>;




// Schemas for /api/v1/voice-cloning/jobs/{job_id}/download



export const ApiV1VoiceCloningJobs{jobId}DownloadSchema = z.object({

});

export type ApiV1VoiceCloningJobs{jobId}Download = z.infer<typeof ApiV1VoiceCloningJobs{jobId}DownloadSchema>;




// Schemas for /api/v1/voice-cloning/jobs/{job_id}/regenerate



export const ApiV1VoiceCloningJobs{jobId}RegenerateSchema = z.object({

});

export type ApiV1VoiceCloningJobs{jobId}Regenerate = z.infer<typeof ApiV1VoiceCloningJobs{jobId}RegenerateSchema>;




// Schemas for /api/v1/user-voices/upload



export const ApiV1UserVoicesUploadSchema = z.object({

});

export type ApiV1UserVoicesUpload = z.infer<typeof ApiV1UserVoicesUploadSchema>;




// Schemas for /api/v1/user-voices/save-from-job/{job_id}



export const ApiV1UserVoicesSaveFromJob{jobId}Schema = z.object({

});

export type ApiV1UserVoicesSaveFromJob{jobId} = z.infer<typeof ApiV1UserVoicesSaveFromJob{jobId}Schema>;




// Schemas for /api/v1/user-voices



export const ApiV1UserVoicesSchema = z.object({

});

export type ApiV1UserVoices = z.infer<typeof ApiV1UserVoicesSchema>;




// Schemas for /api/v1/user-voices/{voice_id}



export const ApiV1UserVoices{voiceId}Schema = z.object({

});

export type ApiV1UserVoices{voiceId} = z.infer<typeof ApiV1UserVoices{voiceId}Schema>;





export const ApiV1UserVoices{voiceId}Schema = z.object({

});

export type ApiV1UserVoices{voiceId} = z.infer<typeof ApiV1UserVoices{voiceId}Schema>;





export const ApiV1UserVoices{voiceId}Schema = z.object({

});

export type ApiV1UserVoices{voiceId} = z.infer<typeof ApiV1UserVoices{voiceId}Schema>;




// Schemas for /api/v1/user-voices/{voice_id}/download



export const ApiV1UserVoices{voiceId}DownloadSchema = z.object({

});

export type ApiV1UserVoices{voiceId}Download = z.infer<typeof ApiV1UserVoices{voiceId}DownloadSchema>;




// Schemas for /api/v1/dev/preprocess



export const ApiV1DevPreprocessSchema = z.object({

});

export type ApiV1DevPreprocess = z.infer<typeof ApiV1DevPreprocessSchema>;




// Schemas for /api/v1/dev/voice-clone/create



export const ApiV1DevVoiceCloneCreateSchema = z.object({

});

export type ApiV1DevVoiceCloneCreate = z.infer<typeof ApiV1DevVoiceCloneCreateSchema>;




// Schemas for /api/v1/dev/voice-clone/status/{job_id}



export const ApiV1DevVoiceCloneStatus{jobId}Schema = z.object({

});

export type ApiV1DevVoiceCloneStatus{jobId} = z.infer<typeof ApiV1DevVoiceCloneStatus{jobId}Schema>;




// Schemas for /api/v1/dev/voice-clone/result/{job_id}



export const ApiV1DevVoiceCloneResult{jobId}Schema = z.object({

});

export type ApiV1DevVoiceCloneResult{jobId} = z.infer<typeof ApiV1DevVoiceCloneResult{jobId}Schema>;




// Schemas for /api/v1/dev/status



export const ApiV1DevStatusSchema = z.object({

});

export type ApiV1DevStatus = z.infer<typeof ApiV1DevStatusSchema>;




// Schemas for /api/v1/voice-creator/languages



export const ApiV1VoiceCreatorLanguagesSchema = z.object({

});

export type ApiV1VoiceCreatorLanguages = z.infer<typeof ApiV1VoiceCreatorLanguagesSchema>;




// Schemas for /api/v1/voice-creator/voices



export const ApiV1VoiceCreatorVoicesSchema = z.object({

});

export type ApiV1VoiceCreatorVoices = z.infer<typeof ApiV1VoiceCreatorVoicesSchema>;




// Schemas for /api/v1/voice-creator/voices/{voice_id}/promo



export const ApiV1VoiceCreatorVoices{voiceId}PromoSchema = z.object({

});

export type ApiV1VoiceCreatorVoices{voiceId}Promo = z.infer<typeof ApiV1VoiceCreatorVoices{voiceId}PromoSchema>;




// Schemas for /api/v1/voice-creator/synthesize



export const ApiV1VoiceCreatorSynthesizeSchema = z.object({

});

export type ApiV1VoiceCreatorSynthesize = z.infer<typeof ApiV1VoiceCreatorSynthesizeSchema>;




// Schemas for /api/v1/voice-creator/health



export const ApiV1VoiceCreatorHealthSchema = z.object({

});

export type ApiV1VoiceCreatorHealth = z.infer<typeof ApiV1VoiceCreatorHealthSchema>;




// Schemas for /api/v1/dubber/analyze



export const ApiV1DubberAnalyzeSchema = z.object({

});

export type ApiV1DubberAnalyze = z.infer<typeof ApiV1DubberAnalyzeSchema>;




// Schemas for /api/v1/dubber/analyze/{analyze_id}



export const ApiV1DubberAnalyze{analyzeId}Schema = z.object({

});

export type ApiV1DubberAnalyze{analyzeId} = z.infer<typeof ApiV1DubberAnalyze{analyzeId}Schema>;




// Schemas for /api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample



export const ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleSchema = z.object({

});

export type ApiV1DubberAnalyze{analyzeId}Speakers{label}Sample = z.infer<typeof ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleSchema>;




// Schemas for /api/v1/dubber/analyze/{analyze_id}/translate



export const ApiV1DubberAnalyze{analyzeId}TranslateSchema = z.object({

});

export type ApiV1DubberAnalyze{analyzeId}Translate = z.infer<typeof ApiV1DubberAnalyze{analyzeId}TranslateSchema>;




// Schemas for /api/v1/dubber/translate/{translate_id}



export const ApiV1DubberTranslate{translateId}Schema = z.object({

});

export type ApiV1DubberTranslate{translateId} = z.infer<typeof ApiV1DubberTranslate{translateId}Schema>;




// Schemas for /api/v1/dubber/jobs



export const ApiV1DubberJobsSchema = z.object({

});

export type ApiV1DubberJobs = z.infer<typeof ApiV1DubberJobsSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}



export const ApiV1DubberJobs{jobId}Schema = z.object({

});

export type ApiV1DubberJobs{jobId} = z.infer<typeof ApiV1DubberJobs{jobId}Schema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/result



export const ApiV1DubberJobs{jobId}ResultSchema = z.object({

});

export type ApiV1DubberJobs{jobId}Result = z.infer<typeof ApiV1DubberJobs{jobId}ResultSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/original



export const ApiV1DubberJobs{jobId}OriginalSchema = z.object({

});

export type ApiV1DubberJobs{jobId}Original = z.infer<typeof ApiV1DubberJobs{jobId}OriginalSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/segments



export const ApiV1DubberJobs{jobId}SegmentsSchema = z.object({

});

export type ApiV1DubberJobs{jobId}Segments = z.infer<typeof ApiV1DubberJobs{jobId}SegmentsSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/segments/{index}/audio



export const ApiV1DubberJobs{jobId}Segments{index}AudioSchema = z.object({

});

export type ApiV1DubberJobs{jobId}Segments{index}Audio = z.infer<typeof ApiV1DubberJobs{jobId}Segments{index}AudioSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate



export const ApiV1DubberJobs{jobId}Segments{index}RegenerateSchema = z.object({

});

export type ApiV1DubberJobs{jobId}Segments{index}Regenerate = z.infer<typeof ApiV1DubberJobs{jobId}Segments{index}RegenerateSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/waveform



export const ApiV1DubberJobs{jobId}WaveformSchema = z.object({

});

export type ApiV1DubberJobs{jobId}Waveform = z.infer<typeof ApiV1DubberJobs{jobId}WaveformSchema>;




// Schemas for /api/v1/dubber/jobs/{job_id}/studio-export



export const ApiV1DubberJobs{jobId}StudioExportSchema = z.object({

});

export type ApiV1DubberJobs{jobId}StudioExport = z.infer<typeof ApiV1DubberJobs{jobId}StudioExportSchema>;




// Schemas for /api/v1/dubber/subtitle/create



export const ApiV1DubberSubtitleCreateSchema = z.object({

});

export type ApiV1DubberSubtitleCreate = z.infer<typeof ApiV1DubberSubtitleCreateSchema>;




// Schemas for /api/v1/dubber/subtitle/{job_id}



export const ApiV1DubberSubtitle{jobId}Schema = z.object({

});

export type ApiV1DubberSubtitle{jobId} = z.infer<typeof ApiV1DubberSubtitle{jobId}Schema>;




// Schemas for /api/v1/dubber/subtitle/{job_id}/srt



export const ApiV1DubberSubtitle{jobId}SrtSchema = z.object({

});

export type ApiV1DubberSubtitle{jobId}Srt = z.infer<typeof ApiV1DubberSubtitle{jobId}SrtSchema>;




// Schemas for /api/v1/dubber/subtitle/{job_id}/vtt



export const ApiV1DubberSubtitle{jobId}VttSchema = z.object({

});

export type ApiV1DubberSubtitle{jobId}Vtt = z.infer<typeof ApiV1DubberSubtitle{jobId}VttSchema>;




// Schemas for /api/v1/dubber/subtitle/{job_id}/video



export const ApiV1DubberSubtitle{jobId}VideoSchema = z.object({

});

export type ApiV1DubberSubtitle{jobId}Video = z.infer<typeof ApiV1DubberSubtitle{jobId}VideoSchema>;




// Schemas for /api/v1/chatbot/sessions



export const ApiV1ChatbotSessionsSchema = z.object({

});

export type ApiV1ChatbotSessions = z.infer<typeof ApiV1ChatbotSessionsSchema>;




// Schemas for /api/v1/chatbot/sessions/{session_id}



export const ApiV1ChatbotSessions{sessionId}Schema = z.object({

});

export type ApiV1ChatbotSessions{sessionId} = z.infer<typeof ApiV1ChatbotSessions{sessionId}Schema>;




// Schemas for /api/v1/chatbot/sessions/{session_id}/media



export const ApiV1ChatbotSessions{sessionId}MediaSchema = z.object({

});

export type ApiV1ChatbotSessions{sessionId}Media = z.infer<typeof ApiV1ChatbotSessions{sessionId}MediaSchema>;





export const ApiV1ChatbotSessions{sessionId}MediaSchema = z.object({

});

export type ApiV1ChatbotSessions{sessionId}Media = z.infer<typeof ApiV1ChatbotSessions{sessionId}MediaSchema>;




// Schemas for /api/v1/chatbot/sessions/{session_id}/media/{media_id}



export const ApiV1ChatbotSessions{sessionId}Media{mediaId}Schema = z.object({

});

export type ApiV1ChatbotSessions{sessionId}Media{mediaId} = z.infer<typeof ApiV1ChatbotSessions{sessionId}Media{mediaId}Schema>;




// Schemas for /api/v1/chatbot/sessions/{session_id}/preview



export const ApiV1ChatbotSessions{sessionId}PreviewSchema = z.object({

});

export type ApiV1ChatbotSessions{sessionId}Preview = z.infer<typeof ApiV1ChatbotSessions{sessionId}PreviewSchema>;




// Schemas for /api/v1/chatbot/sessions/{session_id}/cancel



export const ApiV1ChatbotSessions{sessionId}CancelSchema = z.object({

});

export type ApiV1ChatbotSessions{sessionId}Cancel = z.infer<typeof ApiV1ChatbotSessions{sessionId}CancelSchema>;




// Schemas for /api/v1/chatbot/sessions/{session_id}/clear



export const ApiV1ChatbotSessions{sessionId}ClearSchema = z.object({

});

export type ApiV1ChatbotSessions{sessionId}Clear = z.infer<typeof ApiV1ChatbotSessions{sessionId}ClearSchema>;




// Schemas for /api/v1/chatbot/meta/tts



export const ApiV1ChatbotMetaTtsSchema = z.object({

});

export type ApiV1ChatbotMetaTts = z.infer<typeof ApiV1ChatbotMetaTtsSchema>;




// Schemas for /api/v1/chatbot/meta/ai_transition



export const ApiV1ChatbotMetaAiTransitionSchema = z.object({

});

export type ApiV1ChatbotMetaAiTransition = z.infer<typeof ApiV1ChatbotMetaAiTransitionSchema>;




// Schemas for /api/v1/customer/marketplace/listings



export const ApiV1CustomerMarketplaceListingsSchema = z.object({

});

export type ApiV1CustomerMarketplaceListings = z.infer<typeof ApiV1CustomerMarketplaceListingsSchema>;





export const ApiV1CustomerMarketplaceListingsSchema = z.object({

});

export type ApiV1CustomerMarketplaceListings = z.infer<typeof ApiV1CustomerMarketplaceListingsSchema>;




// Schemas for /api/v1/customer/marketplace/listings/mine



export const ApiV1CustomerMarketplaceListingsMineSchema = z.object({

});

export type ApiV1CustomerMarketplaceListingsMine = z.infer<typeof ApiV1CustomerMarketplaceListingsMineSchema>;




// Schemas for /api/v1/customer/marketplace/listings/{listing_id}



export const ApiV1CustomerMarketplaceListings{listingId}Schema = z.object({

});

export type ApiV1CustomerMarketplaceListings{listingId} = z.infer<typeof ApiV1CustomerMarketplaceListings{listingId}Schema>;




// Schemas for /api/v1/customer/marketplace/listings/{listing_id}/preview-audio



export const ApiV1CustomerMarketplaceListings{listingId}PreviewAudioSchema = z.object({

});

export type ApiV1CustomerMarketplaceListings{listingId}PreviewAudio = z.infer<typeof ApiV1CustomerMarketplaceListings{listingId}PreviewAudioSchema>;




// Schemas for /api/v1/customer/marketplace/offers



export const ApiV1CustomerMarketplaceOffersSchema = z.object({

});

export type ApiV1CustomerMarketplaceOffers = z.infer<typeof ApiV1CustomerMarketplaceOffersSchema>;




// Schemas for /api/v1/customer/marketplace/offers/incoming



export const ApiV1CustomerMarketplaceOffersIncomingSchema = z.object({

});

export type ApiV1CustomerMarketplaceOffersIncoming = z.infer<typeof ApiV1CustomerMarketplaceOffersIncomingSchema>;




// Schemas for /api/v1/customer/marketplace/offers/sent



export const ApiV1CustomerMarketplaceOffersSentSchema = z.object({

});

export type ApiV1CustomerMarketplaceOffersSent = z.infer<typeof ApiV1CustomerMarketplaceOffersSentSchema>;




// Schemas for /api/v1/customer/marketplace/offers/{offer_id}/respond



export const ApiV1CustomerMarketplaceOffers{offerId}RespondSchema = z.object({

});

export type ApiV1CustomerMarketplaceOffers{offerId}Respond = z.infer<typeof ApiV1CustomerMarketplaceOffers{offerId}RespondSchema>;




// Schemas for /api/v1/customer/marketplace/consents/{offer_id}/sign



export const ApiV1CustomerMarketplaceConsents{offerId}SignSchema = z.object({

});

export type ApiV1CustomerMarketplaceConsents{offerId}Sign = z.infer<typeof ApiV1CustomerMarketplaceConsents{offerId}SignSchema>;




// Schemas for /api/v1/customer/marketplace/consents/offer/{offer_id}



export const ApiV1CustomerMarketplaceConsentsOffer{offerId}Schema = z.object({

});

export type ApiV1CustomerMarketplaceConsentsOffer{offerId} = z.infer<typeof ApiV1CustomerMarketplaceConsentsOffer{offerId}Schema>;




// Schemas for /api/v1/customer/marketplace/consents/{consent_id}/pdf



export const ApiV1CustomerMarketplaceConsents{consentId}PdfSchema = z.object({

});

export type ApiV1CustomerMarketplaceConsents{consentId}Pdf = z.infer<typeof ApiV1CustomerMarketplaceConsents{consentId}PdfSchema>;




// Schemas for /api/v1/lead/submit



export const ApiV1LeadSubmitSchema = z.object({

});

export type ApiV1LeadSubmit = z.infer<typeof ApiV1LeadSubmitSchema>;




// Schemas for /api/sdk/v1/voice-cloning/clone



export const ApiSdkV1VoiceCloningCloneSchema = z.object({

});

export type ApiSdkV1VoiceCloningClone = z.infer<typeof ApiSdkV1VoiceCloningCloneSchema>;




// Schemas for /api/sdk/v1/voice-cloning/jobs/{job_id}



export const ApiSdkV1VoiceCloningJobs{jobId}Schema = z.object({

});

export type ApiSdkV1VoiceCloningJobs{jobId} = z.infer<typeof ApiSdkV1VoiceCloningJobs{jobId}Schema>;




// Schemas for /api/sdk/v1/voice-cloning/jobs/{job_id}/download



export const ApiSdkV1VoiceCloningJobs{jobId}DownloadSchema = z.object({

});

export type ApiSdkV1VoiceCloningJobs{jobId}Download = z.infer<typeof ApiSdkV1VoiceCloningJobs{jobId}DownloadSchema>;




// Schemas for /api/sdk/v1/voice-cloning/usage



export const ApiSdkV1VoiceCloningUsageSchema = z.object({

});

export type ApiSdkV1VoiceCloningUsage = z.infer<typeof ApiSdkV1VoiceCloningUsageSchema>;



