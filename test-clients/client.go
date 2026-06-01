package client

import (
	"context"
	"encoding/json"
	"io"
	"net/http"
)

type Client struct {
	BaseURL    string
	HTTPClient *http.Client
}

func NewClient(baseURL string) *Client {
	return &Client{
		BaseURL:    baseURL,
		HTTPClient: &http.Client{},
	}
}


type HealthResponse struct {




	Status string `json:"status"`



}


func (c *Client) HealthGET(ctx context.Context) (*HealthResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/health", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result HealthResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthRegisterActorResponse struct {






}


func (c *Client) ApiV1AuthRegisterActorPOST(ctx context.Context) (*ApiV1AuthRegisterActorResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/register/actor", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthRegisterActorResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthRegisterSuperadminResponse struct {






}


func (c *Client) ApiV1AuthRegisterSuperadminPOST(ctx context.Context) (*ApiV1AuthRegisterSuperadminResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/register/superadmin", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthRegisterSuperadminResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthRegisterCustomerResponse struct {






}


func (c *Client) ApiV1AuthRegisterCustomerPOST(ctx context.Context) (*ApiV1AuthRegisterCustomerResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/register/customer", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthRegisterCustomerResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthLoginResponse struct {






}


func (c *Client) ApiV1AuthLoginPOST(ctx context.Context) (*ApiV1AuthLoginResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/login", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthLoginResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthForgotPasswordResponse struct {






}


func (c *Client) ApiV1AuthForgotPasswordPOST(ctx context.Context) (*ApiV1AuthForgotPasswordResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/forgot-password", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthForgotPasswordResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthResetPasswordResponse struct {






}


func (c *Client) ApiV1AuthResetPasswordPOST(ctx context.Context) (*ApiV1AuthResetPasswordResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/reset-password", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthResetPasswordResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthForceChangePasswordResponse struct {






}


func (c *Client) ApiV1AuthForceChangePasswordPOST(ctx context.Context) (*ApiV1AuthForceChangePasswordResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/force-change-password", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthForceChangePasswordResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthVerifyEmailResponse struct {






}


func (c *Client) ApiV1AuthVerifyEmailPOST(ctx context.Context) (*ApiV1AuthVerifyEmailResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/verify-email", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthVerifyEmailResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AuthRefreshResponse struct {






}


func (c *Client) ApiV1AuthRefreshPOST(ctx context.Context) (*ApiV1AuthRefreshResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/auth/refresh", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AuthRefreshResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProfileMeResponse struct {











}


func (c *Client) ApiV1ProfileMeGET(ctx context.Context) (*ApiV1ProfileMeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/profile/me", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProfileMeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1ProfileMePATCH(ctx context.Context) (*ApiV1ProfileMeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/profile/me", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProfileMeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProfileChangePasswordResponse struct {






}


func (c *Client) ApiV1ProfileChangePasswordPOST(ctx context.Context) (*ApiV1ProfileChangePasswordResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/profile/change-password", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProfileChangePasswordResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProfileAvatarResponse struct {






}


func (c *Client) ApiV1ProfileAvatarPOST(ctx context.Context) (*ApiV1ProfileAvatarResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/profile/avatar", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProfileAvatarResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProfileAvatar{userId}Response struct {






}


func (c *Client) ApiV1ProfileAvatar{userId}GET(ctx context.Context) (*ApiV1ProfileAvatar{userId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/profile/avatar/{user_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProfileAvatar{userId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyRegisterResponse struct {






}


func (c *Client) ApiV1AgencyRegisterPOST(ctx context.Context) (*ApiV1AgencyRegisterResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/agency/register", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyRegisterResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Agency{studioId}Response struct {






}


func (c *Client) ApiV1Agency{studioId}DELETE(ctx context.Context) (*ApiV1Agency{studioId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/agency/{studio_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Agency{studioId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyStaffResponse struct {











}


func (c *Client) ApiV1AgencyStaffGET(ctx context.Context) (*ApiV1AgencyStaffResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/agency/staff", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyStaffResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1AgencyStaffPOST(ctx context.Context) (*ApiV1AgencyStaffResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/agency/staff", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyStaffResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyStaff{memberId}Response struct {






}


func (c *Client) ApiV1AgencyStaff{memberId}DELETE(ctx context.Context) (*ApiV1AgencyStaff{memberId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/agency/staff/{member_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyStaff{memberId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyStaff{memberId}DeactivateResponse struct {






}


func (c *Client) ApiV1AgencyStaff{memberId}DeactivatePATCH(ctx context.Context) (*ApiV1AgencyStaff{memberId}DeactivateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/agency/staff/{member_id}/deactivate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyStaff{memberId}DeactivateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyStaff{memberId}ActivateResponse struct {






}


func (c *Client) ApiV1AgencyStaff{memberId}ActivatePATCH(ctx context.Context) (*ApiV1AgencyStaff{memberId}ActivateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/agency/staff/{member_id}/activate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyStaff{memberId}ActivateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyStaff{memberId}RoleResponse struct {






}


func (c *Client) ApiV1AgencyStaff{memberId}RolePATCH(ctx context.Context) (*ApiV1AgencyStaff{memberId}RoleResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/agency/staff/{member_id}/role", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyStaff{memberId}RoleResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyInvitationsResponse struct {











}


func (c *Client) ApiV1AgencyInvitationsGET(ctx context.Context) (*ApiV1AgencyInvitationsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/agency/invitations", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyInvitationsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1AgencyInvitationsPOST(ctx context.Context) (*ApiV1AgencyInvitationsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/agency/invitations", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyInvitationsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyInvitations{invitationId}ResendResponse struct {






}


func (c *Client) ApiV1AgencyInvitations{invitationId}ResendPOST(ctx context.Context) (*ApiV1AgencyInvitations{invitationId}ResendResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/agency/invitations/{invitation_id}/resend", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyInvitations{invitationId}ResendResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1AgencyInvitations{invitationId}Response struct {






}


func (c *Client) ApiV1AgencyInvitations{invitationId}DELETE(ctx context.Context) (*ApiV1AgencyInvitations{invitationId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/agency/invitations/{invitation_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1AgencyInvitations{invitationId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsPackagesResponse struct {











}


func (c *Client) ApiV1SubscriptionsPackagesGET(ctx context.Context) (*ApiV1SubscriptionsPackagesResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/subscriptions/packages", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackagesResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1SubscriptionsPackagesPOST(ctx context.Context) (*ApiV1SubscriptionsPackagesResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/subscriptions/packages", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackagesResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsPackages{packageId}Response struct {
















}


func (c *Client) ApiV1SubscriptionsPackages{packageId}GET(ctx context.Context) (*ApiV1SubscriptionsPackages{packageId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/subscriptions/packages/{package_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackages{packageId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1SubscriptionsPackages{packageId}PATCH(ctx context.Context) (*ApiV1SubscriptionsPackages{packageId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/subscriptions/packages/{package_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackages{packageId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1SubscriptionsPackages{packageId}DELETE(ctx context.Context) (*ApiV1SubscriptionsPackages{packageId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/subscriptions/packages/{package_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackages{packageId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsPackagesAllAdminResponse struct {






}


func (c *Client) ApiV1SubscriptionsPackagesAllAdminGET(ctx context.Context) (*ApiV1SubscriptionsPackagesAllAdminResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/subscriptions/packages/all/admin", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackagesAllAdminResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsPackages{packageId}ActivateResponse struct {






}


func (c *Client) ApiV1SubscriptionsPackages{packageId}ActivatePATCH(ctx context.Context) (*ApiV1SubscriptionsPackages{packageId}ActivateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/subscriptions/packages/{package_id}/activate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackages{packageId}ActivateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsPackages{packageId}DeactivateResponse struct {






}


func (c *Client) ApiV1SubscriptionsPackages{packageId}DeactivatePATCH(ctx context.Context) (*ApiV1SubscriptionsPackages{packageId}DeactivateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/subscriptions/packages/{package_id}/deactivate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsPackages{packageId}DeactivateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioUpgradeResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioUpgradePOST(ctx context.Context) (*ApiV1SubscriptionsStudioUpgradeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/subscriptions/studio/upgrade", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioUpgradeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioDowngradeResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioDowngradePOST(ctx context.Context) (*ApiV1SubscriptionsStudioDowngradeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/subscriptions/studio/downgrade", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioDowngradeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioDowngradeCancelResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioDowngradeCancelDELETE(ctx context.Context) (*ApiV1SubscriptionsStudioDowngradeCancelResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/subscriptions/studio/downgrade/cancel", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioDowngradeCancelResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioCancelResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioCancelPOST(ctx context.Context) (*ApiV1SubscriptionsStudioCancelResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/subscriptions/studio/cancel", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioCancelResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioHistoryResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioHistoryGET(ctx context.Context) (*ApiV1SubscriptionsStudioHistoryResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/subscriptions/studio/history", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioHistoryResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioCurrentResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioCurrentGET(ctx context.Context) (*ApiV1SubscriptionsStudioCurrentResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/subscriptions/studio/current", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioCurrentResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioPortalResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioPortalPOST(ctx context.Context) (*ApiV1SubscriptionsStudioPortalResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/subscriptions/studio/portal", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioPortalResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1SubscriptionsStudioResponse struct {






}


func (c *Client) ApiV1SubscriptionsStudioPOST(ctx context.Context) (*ApiV1SubscriptionsStudioResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/subscriptions/studio", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1SubscriptionsStudioResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1NotificationsResponse struct {











}


func (c *Client) ApiV1NotificationsGET(ctx context.Context) (*ApiV1NotificationsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/notifications", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1NotificationsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1NotificationsDELETE(ctx context.Context) (*ApiV1NotificationsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/notifications", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1NotificationsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1NotificationsUnreadCountResponse struct {






}


func (c *Client) ApiV1NotificationsUnreadCountGET(ctx context.Context) (*ApiV1NotificationsUnreadCountResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/notifications/unread-count", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1NotificationsUnreadCountResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Notifications{notificationId}ReadResponse struct {






}


func (c *Client) ApiV1Notifications{notificationId}ReadPATCH(ctx context.Context) (*ApiV1Notifications{notificationId}ReadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/notifications/{notification_id}/read", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Notifications{notificationId}ReadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1NotificationsReadAllResponse struct {






}


func (c *Client) ApiV1NotificationsReadAllPATCH(ctx context.Context) (*ApiV1NotificationsReadAllResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/notifications/read-all", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1NotificationsReadAllResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Notifications{notificationId}Response struct {






}


func (c *Client) ApiV1Notifications{notificationId}DELETE(ctx context.Context) (*ApiV1Notifications{notificationId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/notifications/{notification_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Notifications{notificationId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1NotificationsStreamResponse struct {






}


func (c *Client) ApiV1NotificationsStreamGET(ctx context.Context) (*ApiV1NotificationsStreamResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/notifications/stream", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1NotificationsStreamResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1NotificationsTestTriggerResponse struct {






}


func (c *Client) ApiV1NotificationsTestTriggerPOST(ctx context.Context) (*ApiV1NotificationsTestTriggerResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/notifications/test/trigger", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1NotificationsTestTriggerResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProjectsResponse struct {











}


func (c *Client) ApiV1ProjectsPOST(ctx context.Context) (*ApiV1ProjectsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1ProjectsGET(ctx context.Context) (*ApiV1ProjectsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/projects", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Projects{projectId}Response struct {
















}


func (c *Client) ApiV1Projects{projectId}GET(ctx context.Context) (*ApiV1Projects{projectId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/projects/{project_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1Projects{projectId}PATCH(ctx context.Context) (*ApiV1Projects{projectId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/projects/{project_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1Projects{projectId}DELETE(ctx context.Context) (*ApiV1Projects{projectId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/projects/{project_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Projects{projectId}InviteActorResponse struct {






}


func (c *Client) ApiV1Projects{projectId}InviteActorPOST(ctx context.Context) (*ApiV1Projects{projectId}InviteActorResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects/{project_id}/invite-actor", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}InviteActorResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProjectsInvitations{invitationId}AcceptResponse struct {






}


func (c *Client) ApiV1ProjectsInvitations{invitationId}AcceptPOST(ctx context.Context) (*ApiV1ProjectsInvitations{invitationId}AcceptResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects/invitations/{invitation_id}/accept", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsInvitations{invitationId}AcceptResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProjectsInvitations{invitationId}RejectResponse struct {






}


func (c *Client) ApiV1ProjectsInvitations{invitationId}RejectPOST(ctx context.Context) (*ApiV1ProjectsInvitations{invitationId}RejectResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects/invitations/{invitation_id}/reject", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsInvitations{invitationId}RejectResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Projects{projectId}ActorsResponse struct {






}


func (c *Client) ApiV1Projects{projectId}ActorsGET(ctx context.Context) (*ApiV1Projects{projectId}ActorsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/projects/{project_id}/actors", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}ActorsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProjectsInvitationsMyInvitationsResponse struct {






}


func (c *Client) ApiV1ProjectsInvitationsMyInvitationsGET(ctx context.Context) (*ApiV1ProjectsInvitationsMyInvitationsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/projects/invitations/my-invitations", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsInvitationsMyInvitationsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Projects{projectId}ConsentRequestResponse struct {






}


func (c *Client) ApiV1Projects{projectId}ConsentRequestPOST(ctx context.Context) (*ApiV1Projects{projectId}ConsentRequestResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects/{project_id}/consent-request", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}ConsentRequestResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1Projects{projectId}ConsentsResponse struct {






}


func (c *Client) ApiV1Projects{projectId}ConsentsGET(ctx context.Context) (*ApiV1Projects{projectId}ConsentsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/projects/{project_id}/consents", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1Projects{projectId}ConsentsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProjectsConsents{consentId}ApproveResponse struct {






}


func (c *Client) ApiV1ProjectsConsents{consentId}ApprovePOST(ctx context.Context) (*ApiV1ProjectsConsents{consentId}ApproveResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects/consents/{consent_id}/approve", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsConsents{consentId}ApproveResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ProjectsConsents{consentId}RejectResponse struct {






}


func (c *Client) ApiV1ProjectsConsents{consentId}RejectPOST(ctx context.Context) (*ApiV1ProjectsConsents{consentId}RejectResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/projects/consents/{consent_id}/reject", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ProjectsConsents{consentId}RejectResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ContractsVoiceRightsUploadResponse struct {






}


func (c *Client) ApiV1ContractsVoiceRightsUploadPOST(ctx context.Context) (*ApiV1ContractsVoiceRightsUploadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/contracts/voice-rights/upload", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ContractsVoiceRightsUploadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ContractsNdaUploadResponse struct {






}


func (c *Client) ApiV1ContractsNdaUploadPOST(ctx context.Context) (*ApiV1ContractsNdaUploadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/contracts/nda/upload", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ContractsNdaUploadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ActorsSearchResponse struct {






}


func (c *Client) ApiV1ActorsSearchGET(ctx context.Context) (*ApiV1ActorsSearchResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/actors/search", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ActorsSearchResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1WebhooksStripeResponse struct {






}


func (c *Client) ApiV1WebhooksStripePOST(ctx context.Context) (*ApiV1WebhooksStripeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/webhooks/stripe", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1WebhooksStripeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsProjectsResponse struct {






}


func (c *Client) ApiV1PaymentsProjectsPOST(ctx context.Context) (*ApiV1PaymentsProjectsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/payments/projects", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsProjectsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsProjects{paymentId}Response struct {






}


func (c *Client) ApiV1PaymentsProjects{paymentId}GET(ctx context.Context) (*ApiV1PaymentsProjects{paymentId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/payments/projects/{payment_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsProjects{paymentId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsProjectsByProject{projectId}Response struct {






}


func (c *Client) ApiV1PaymentsProjectsByProject{projectId}GET(ctx context.Context) (*ApiV1PaymentsProjectsByProject{projectId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/payments/projects/by-project/{project_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsProjectsByProject{projectId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsFeeBreakdownResponse struct {






}


func (c *Client) ApiV1PaymentsFeeBreakdownGET(ctx context.Context) (*ApiV1PaymentsFeeBreakdownResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/payments/fee-breakdown", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsFeeBreakdownResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsPayoutsResponse struct {






}


func (c *Client) ApiV1PaymentsPayoutsPOST(ctx context.Context) (*ApiV1PaymentsPayoutsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/payments/payouts", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsPayoutsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsPayoutsExecuteResponse struct {






}


func (c *Client) ApiV1PaymentsPayoutsExecutePOST(ctx context.Context) (*ApiV1PaymentsPayoutsExecuteResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/payments/payouts/execute", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsPayoutsExecuteResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsPayouts{payoutId}Response struct {






}


func (c *Client) ApiV1PaymentsPayouts{payoutId}GET(ctx context.Context) (*ApiV1PaymentsPayouts{payoutId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/payments/payouts/{payout_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsPayouts{payoutId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1PaymentsPayoutsPendingListResponse struct {






}


func (c *Client) ApiV1PaymentsPayoutsPendingListGET(ctx context.Context) (*ApiV1PaymentsPayoutsPendingListResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/payments/payouts/pending/list", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1PaymentsPayoutsPendingListResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerSubscriptionResponse struct {











}


func (c *Client) ApiV1CustomerSubscriptionGET(ctx context.Context) (*ApiV1CustomerSubscriptionResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/subscription", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerSubscriptionResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1CustomerSubscriptionPOST(ctx context.Context) (*ApiV1CustomerSubscriptionResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/customer/subscription", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerSubscriptionResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerSubscriptionHistoryResponse struct {






}


func (c *Client) ApiV1CustomerSubscriptionHistoryGET(ctx context.Context) (*ApiV1CustomerSubscriptionHistoryResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/subscription/history", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerSubscriptionHistoryResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerSubscriptionStatusResponse struct {






}


func (c *Client) ApiV1CustomerSubscriptionStatusGET(ctx context.Context) (*ApiV1CustomerSubscriptionStatusResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/subscription/status", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerSubscriptionStatusResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerSubscriptionPortalResponse struct {






}


func (c *Client) ApiV1CustomerSubscriptionPortalPOST(ctx context.Context) (*ApiV1CustomerSubscriptionPortalResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/customer/subscription/portal", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerSubscriptionPortalResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCloningCloneResponse struct {






}


func (c *Client) ApiV1VoiceCloningClonePOST(ctx context.Context) (*ApiV1VoiceCloningCloneResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/voice-cloning/clone", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningCloneResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCloningQuotaResponse struct {






}


func (c *Client) ApiV1VoiceCloningQuotaGET(ctx context.Context) (*ApiV1VoiceCloningQuotaResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-cloning/quota", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningQuotaResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCloningJobsResponse struct {






}


func (c *Client) ApiV1VoiceCloningJobsGET(ctx context.Context) (*ApiV1VoiceCloningJobsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-cloning/jobs", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningJobsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCloningJobs{jobId}Response struct {
















}


func (c *Client) ApiV1VoiceCloningJobs{jobId}GET(ctx context.Context) (*ApiV1VoiceCloningJobs{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-cloning/jobs/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningJobs{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1VoiceCloningJobs{jobId}PATCH(ctx context.Context) (*ApiV1VoiceCloningJobs{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/voice-cloning/jobs/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningJobs{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1VoiceCloningJobs{jobId}DELETE(ctx context.Context) (*ApiV1VoiceCloningJobs{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/voice-cloning/jobs/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningJobs{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCloningJobs{jobId}DownloadResponse struct {






}


func (c *Client) ApiV1VoiceCloningJobs{jobId}DownloadGET(ctx context.Context) (*ApiV1VoiceCloningJobs{jobId}DownloadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-cloning/jobs/{job_id}/download", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningJobs{jobId}DownloadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCloningJobs{jobId}RegenerateResponse struct {






}


func (c *Client) ApiV1VoiceCloningJobs{jobId}RegeneratePOST(ctx context.Context) (*ApiV1VoiceCloningJobs{jobId}RegenerateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/voice-cloning/jobs/{job_id}/regenerate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCloningJobs{jobId}RegenerateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1UserVoicesUploadResponse struct {






}


func (c *Client) ApiV1UserVoicesUploadPOST(ctx context.Context) (*ApiV1UserVoicesUploadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/user-voices/upload", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoicesUploadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1UserVoicesSaveFromJob{jobId}Response struct {






}


func (c *Client) ApiV1UserVoicesSaveFromJob{jobId}POST(ctx context.Context) (*ApiV1UserVoicesSaveFromJob{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/user-voices/save-from-job/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoicesSaveFromJob{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1UserVoicesResponse struct {






}


func (c *Client) ApiV1UserVoicesGET(ctx context.Context) (*ApiV1UserVoicesResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/user-voices", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoicesResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1UserVoices{voiceId}Response struct {
















}


func (c *Client) ApiV1UserVoices{voiceId}GET(ctx context.Context) (*ApiV1UserVoices{voiceId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/user-voices/{voice_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoices{voiceId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1UserVoices{voiceId}PATCH(ctx context.Context) (*ApiV1UserVoices{voiceId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/user-voices/{voice_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoices{voiceId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1UserVoices{voiceId}DELETE(ctx context.Context) (*ApiV1UserVoices{voiceId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/user-voices/{voice_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoices{voiceId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1UserVoices{voiceId}DownloadResponse struct {






}


func (c *Client) ApiV1UserVoices{voiceId}DownloadGET(ctx context.Context) (*ApiV1UserVoices{voiceId}DownloadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/user-voices/{voice_id}/download", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1UserVoices{voiceId}DownloadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DevPreprocessResponse struct {






}


func (c *Client) ApiV1DevPreprocessPOST(ctx context.Context) (*ApiV1DevPreprocessResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dev/preprocess", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DevPreprocessResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DevVoiceCloneCreateResponse struct {






}


func (c *Client) ApiV1DevVoiceCloneCreatePOST(ctx context.Context) (*ApiV1DevVoiceCloneCreateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dev/voice-clone/create", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DevVoiceCloneCreateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DevVoiceCloneStatus{jobId}Response struct {






}


func (c *Client) ApiV1DevVoiceCloneStatus{jobId}GET(ctx context.Context) (*ApiV1DevVoiceCloneStatus{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dev/voice-clone/status/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DevVoiceCloneStatus{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DevVoiceCloneResult{jobId}Response struct {






}


func (c *Client) ApiV1DevVoiceCloneResult{jobId}GET(ctx context.Context) (*ApiV1DevVoiceCloneResult{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dev/voice-clone/result/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DevVoiceCloneResult{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DevStatusResponse struct {






}


func (c *Client) ApiV1DevStatusGET(ctx context.Context) (*ApiV1DevStatusResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dev/status", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DevStatusResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCreatorLanguagesResponse struct {






}


func (c *Client) ApiV1VoiceCreatorLanguagesGET(ctx context.Context) (*ApiV1VoiceCreatorLanguagesResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-creator/languages", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCreatorLanguagesResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCreatorVoicesResponse struct {






}


func (c *Client) ApiV1VoiceCreatorVoicesGET(ctx context.Context) (*ApiV1VoiceCreatorVoicesResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-creator/voices", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCreatorVoicesResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCreatorVoices{voiceId}PromoResponse struct {






}


func (c *Client) ApiV1VoiceCreatorVoices{voiceId}PromoGET(ctx context.Context) (*ApiV1VoiceCreatorVoices{voiceId}PromoResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-creator/voices/{voice_id}/promo", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCreatorVoices{voiceId}PromoResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCreatorSynthesizeResponse struct {






}


func (c *Client) ApiV1VoiceCreatorSynthesizePOST(ctx context.Context) (*ApiV1VoiceCreatorSynthesizeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/voice-creator/synthesize", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCreatorSynthesizeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1VoiceCreatorHealthResponse struct {






}


func (c *Client) ApiV1VoiceCreatorHealthGET(ctx context.Context) (*ApiV1VoiceCreatorHealthResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/voice-creator/health", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1VoiceCreatorHealthResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberAnalyzeResponse struct {






}


func (c *Client) ApiV1DubberAnalyzePOST(ctx context.Context) (*ApiV1DubberAnalyzeResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dubber/analyze", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberAnalyzeResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberAnalyze{analyzeId}Response struct {






}


func (c *Client) ApiV1DubberAnalyze{analyzeId}GET(ctx context.Context) (*ApiV1DubberAnalyze{analyzeId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/analyze/{analyze_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberAnalyze{analyzeId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse struct {






}


func (c *Client) ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleGET(ctx context.Context) (*ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/analyze/{analyze_id}/speakers/{label}/sample", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberAnalyze{analyzeId}Speakers{label}SampleResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberAnalyze{analyzeId}TranslateResponse struct {






}


func (c *Client) ApiV1DubberAnalyze{analyzeId}TranslatePOST(ctx context.Context) (*ApiV1DubberAnalyze{analyzeId}TranslateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dubber/analyze/{analyze_id}/translate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberAnalyze{analyzeId}TranslateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberTranslate{translateId}Response struct {






}


func (c *Client) ApiV1DubberTranslate{translateId}GET(ctx context.Context) (*ApiV1DubberTranslate{translateId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/translate/{translate_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberTranslate{translateId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobsResponse struct {






}


func (c *Client) ApiV1DubberJobsPOST(ctx context.Context) (*ApiV1DubberJobsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dubber/jobs", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}Response struct {






}


func (c *Client) ApiV1DubberJobs{jobId}GET(ctx context.Context) (*ApiV1DubberJobs{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/jobs/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}ResultResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}ResultGET(ctx context.Context) (*ApiV1DubberJobs{jobId}ResultResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/result", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}ResultResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}OriginalResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}OriginalGET(ctx context.Context) (*ApiV1DubberJobs{jobId}OriginalResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/original", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}OriginalResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}SegmentsResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}SegmentsGET(ctx context.Context) (*ApiV1DubberJobs{jobId}SegmentsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/segments", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}SegmentsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}Segments{index}AudioResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}Segments{index}AudioGET(ctx context.Context) (*ApiV1DubberJobs{jobId}Segments{index}AudioResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/segments/{index}/audio", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}Segments{index}AudioResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}Segments{index}RegeneratePOST(ctx context.Context) (*ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/segments/{index}/regenerate", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}Segments{index}RegenerateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}WaveformResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}WaveformGET(ctx context.Context) (*ApiV1DubberJobs{jobId}WaveformResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/waveform", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}WaveformResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberJobs{jobId}StudioExportResponse struct {






}


func (c *Client) ApiV1DubberJobs{jobId}StudioExportPOST(ctx context.Context) (*ApiV1DubberJobs{jobId}StudioExportResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dubber/jobs/{job_id}/studio-export", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberJobs{jobId}StudioExportResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberSubtitleCreateResponse struct {






}


func (c *Client) ApiV1DubberSubtitleCreatePOST(ctx context.Context) (*ApiV1DubberSubtitleCreateResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/dubber/subtitle/create", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberSubtitleCreateResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberSubtitle{jobId}Response struct {






}


func (c *Client) ApiV1DubberSubtitle{jobId}GET(ctx context.Context) (*ApiV1DubberSubtitle{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/subtitle/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberSubtitle{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberSubtitle{jobId}SrtResponse struct {






}


func (c *Client) ApiV1DubberSubtitle{jobId}SrtGET(ctx context.Context) (*ApiV1DubberSubtitle{jobId}SrtResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/subtitle/{job_id}/srt", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberSubtitle{jobId}SrtResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberSubtitle{jobId}VttResponse struct {






}


func (c *Client) ApiV1DubberSubtitle{jobId}VttGET(ctx context.Context) (*ApiV1DubberSubtitle{jobId}VttResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/subtitle/{job_id}/vtt", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberSubtitle{jobId}VttResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1DubberSubtitle{jobId}VideoResponse struct {






}


func (c *Client) ApiV1DubberSubtitle{jobId}VideoGET(ctx context.Context) (*ApiV1DubberSubtitle{jobId}VideoResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/dubber/subtitle/{job_id}/video", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1DubberSubtitle{jobId}VideoResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessionsResponse struct {






}


func (c *Client) ApiV1ChatbotSessionsPOST(ctx context.Context) (*ApiV1ChatbotSessionsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/chatbot/sessions", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessionsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessions{sessionId}Response struct {






}


func (c *Client) ApiV1ChatbotSessions{sessionId}GET(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessions{sessionId}MediaResponse struct {











}


func (c *Client) ApiV1ChatbotSessions{sessionId}MediaPOST(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}MediaResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}/media", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}MediaResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1ChatbotSessions{sessionId}MediaGET(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}MediaResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}/media", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}MediaResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessions{sessionId}Media{mediaId}Response struct {






}


func (c *Client) ApiV1ChatbotSessions{sessionId}Media{mediaId}DELETE(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}Media{mediaId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}/media/{media_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}Media{mediaId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessions{sessionId}PreviewResponse struct {






}


func (c *Client) ApiV1ChatbotSessions{sessionId}PreviewGET(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}PreviewResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}/preview", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}PreviewResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessions{sessionId}CancelResponse struct {






}


func (c *Client) ApiV1ChatbotSessions{sessionId}CancelPOST(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}CancelResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}/cancel", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}CancelResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotSessions{sessionId}ClearResponse struct {






}


func (c *Client) ApiV1ChatbotSessions{sessionId}ClearPOST(ctx context.Context) (*ApiV1ChatbotSessions{sessionId}ClearResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/chatbot/sessions/{session_id}/clear", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotSessions{sessionId}ClearResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotMetaTtsResponse struct {






}


func (c *Client) ApiV1ChatbotMetaTtsGET(ctx context.Context) (*ApiV1ChatbotMetaTtsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/chatbot/meta/tts", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotMetaTtsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1ChatbotMetaAiTransitionResponse struct {






}


func (c *Client) ApiV1ChatbotMetaAiTransitionGET(ctx context.Context) (*ApiV1ChatbotMetaAiTransitionResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/chatbot/meta/ai_transition", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1ChatbotMetaAiTransitionResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceListingsResponse struct {











}


func (c *Client) ApiV1CustomerMarketplaceListingsGET(ctx context.Context) (*ApiV1CustomerMarketplaceListingsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/listings", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceListingsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

func (c *Client) ApiV1CustomerMarketplaceListingsPOST(ctx context.Context) (*ApiV1CustomerMarketplaceListingsResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/customer/marketplace/listings", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceListingsResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceListingsMineResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceListingsMineGET(ctx context.Context) (*ApiV1CustomerMarketplaceListingsMineResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/listings/mine", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceListingsMineResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceListings{listingId}Response struct {






}


func (c *Client) ApiV1CustomerMarketplaceListings{listingId}DELETE(ctx context.Context) (*ApiV1CustomerMarketplaceListings{listingId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "DELETE", c.BaseURL+"/api/v1/customer/marketplace/listings/{listing_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceListings{listingId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceListings{listingId}PreviewAudioGET(ctx context.Context) (*ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/listings/{listing_id}/preview-audio", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceListings{listingId}PreviewAudioResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceOffersResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceOffersPOST(ctx context.Context) (*ApiV1CustomerMarketplaceOffersResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/customer/marketplace/offers", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceOffersResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceOffersIncomingResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceOffersIncomingGET(ctx context.Context) (*ApiV1CustomerMarketplaceOffersIncomingResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/offers/incoming", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceOffersIncomingResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceOffersSentResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceOffersSentGET(ctx context.Context) (*ApiV1CustomerMarketplaceOffersSentResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/offers/sent", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceOffersSentResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceOffers{offerId}RespondResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceOffers{offerId}RespondPATCH(ctx context.Context) (*ApiV1CustomerMarketplaceOffers{offerId}RespondResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "PATCH", c.BaseURL+"/api/v1/customer/marketplace/offers/{offer_id}/respond", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceOffers{offerId}RespondResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceConsents{offerId}SignResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceConsents{offerId}SignPOST(ctx context.Context) (*ApiV1CustomerMarketplaceConsents{offerId}SignResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/customer/marketplace/consents/{offer_id}/sign", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceConsents{offerId}SignResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceConsentsOffer{offerId}Response struct {






}


func (c *Client) ApiV1CustomerMarketplaceConsentsOffer{offerId}GET(ctx context.Context) (*ApiV1CustomerMarketplaceConsentsOffer{offerId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/consents/offer/{offer_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceConsentsOffer{offerId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1CustomerMarketplaceConsents{consentId}PdfResponse struct {






}


func (c *Client) ApiV1CustomerMarketplaceConsents{consentId}PdfGET(ctx context.Context) (*ApiV1CustomerMarketplaceConsents{consentId}PdfResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/v1/customer/marketplace/consents/{consent_id}/pdf", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1CustomerMarketplaceConsents{consentId}PdfResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiV1LeadSubmitResponse struct {






}


func (c *Client) ApiV1LeadSubmitPOST(ctx context.Context) (*ApiV1LeadSubmitResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/v1/lead/submit", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiV1LeadSubmitResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiSdkV1VoiceCloningCloneResponse struct {






}


func (c *Client) ApiSdkV1VoiceCloningClonePOST(ctx context.Context) (*ApiSdkV1VoiceCloningCloneResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "POST", c.BaseURL+"/api/sdk/v1/voice-cloning/clone", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiSdkV1VoiceCloningCloneResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiSdkV1VoiceCloningJobs{jobId}Response struct {






}


func (c *Client) ApiSdkV1VoiceCloningJobs{jobId}GET(ctx context.Context) (*ApiSdkV1VoiceCloningJobs{jobId}Response, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/sdk/v1/voice-cloning/jobs/{job_id}", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiSdkV1VoiceCloningJobs{jobId}Response
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse struct {






}


func (c *Client) ApiSdkV1VoiceCloningJobs{jobId}DownloadGET(ctx context.Context) (*ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/sdk/v1/voice-cloning/jobs/{job_id}/download", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiSdkV1VoiceCloningJobs{jobId}DownloadResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}


type ApiSdkV1VoiceCloningUsageResponse struct {






}


func (c *Client) ApiSdkV1VoiceCloningUsageGET(ctx context.Context) (*ApiSdkV1VoiceCloningUsageResponse, error) {
	req, err := http.NewRequestWithContext(ctx, "GET", c.BaseURL+"/api/sdk/v1/voice-cloning/usage", nil)
	if err != nil {
		return nil, err
	}

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var result ApiSdkV1VoiceCloningUsageResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, err
	}

	return &result, nil
}

