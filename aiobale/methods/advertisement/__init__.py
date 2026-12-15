from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddCustomIncome(BaleMethod):
    """RPC method `AddCustomIncome` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "AddCustomIncome"
    __returning__ = BaleObject

    type: Optional[int] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    description: Optional[str] = Field(None, alias="3")
    customer_user_id: Optional[int] = Field(None, alias="4")
    customer_name: Optional[str] = Field(None, alias="5")
    payment_method: Optional[int] = Field(None, alias="6")
    payment_date: Optional[int] = Field(None, alias="7")
    deposit_tracking_id: Optional[Any] = Field(None, alias="8")
    ad_id: Optional[Any] = Field(None, alias="9")

class BuildAudienceQuery(BaleMethod):
    """RPC method `BuildAudienceQuery` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "BuildAudienceQuery"
    __returning__ = BaleObject

    definition: Optional[Any] = Field(None, alias="1")

class CalculatePrice(BaleMethod):
    """RPC method `CalculatePrice` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CalculatePrice"
    __returning__ = BaleObject

    spot: Optional[int] = Field(None, alias="1")
    view_count: Optional[int] = Field(None, alias="2")
    click_count: Optional[int] = Field(None, alias="3")
    link: Optional[str] = Field(None, alias="4")
    is_instant: Optional[bool] = Field(None, alias="5")
    tag1: Optional[int] = Field(None, alias="6")
    tag2: Optional[int] = Field(None, alias="7")
    targeting: Optional[Any] = Field(None, alias="8")

class ChangeAccountState(BaleMethod):
    """RPC method `ChangeAccountState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeAccountState"
    __returning__ = BaleObject

    state: Optional[int] = Field(None, alias="1")
    owner_id: Optional[int] = Field(None, alias="2")
    reason: Optional[str] = Field(None, alias="3")

class ChangeAdState(BaleMethod):
    """RPC method `ChangeAdState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeAdState"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")
    reason: Optional[str] = Field(None, alias="3")

class ChangeBonusCodeState(BaleMethod):
    """RPC method `ChangeBonusCodeState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeBonusCodeState"
    __returning__ = BaleObject

    code: Optional[str] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")

class ChangeBusinessLicenseState(BaleMethod):
    """RPC method `ChangeBusinessLicenseState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeBusinessLicenseState"
    __returning__ = BaleObject

    owner_id: Optional[int] = Field(None, alias="1")
    peer_key: Optional[str] = Field(None, alias="2")
    license_type: Optional[int] = Field(None, alias="3")
    status: Optional[int] = Field(None, alias="4")
    rejection_reason: Optional[str] = Field(None, alias="5")
    expires_at: Optional[int] = Field(None, alias="6")

class ChangeCampaignContentState(BaleMethod):
    """RPC method `ChangeCampaignContentState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeCampaignContentState"
    __returning__ = BaleObject

    campaign_id: Optional[str] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")
    reason: Optional[str] = Field(None, alias="3")

class ChangeCampaignState(BaleMethod):
    """RPC method `ChangeCampaignState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeCampaignState"
    __returning__ = BaleObject

    campaign_id: Optional[str] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")
    rejection_reason: Optional[str] = Field(None, alias="3")

class ChangeChannelIncomeOwner(BaleMethod):
    """RPC method `ChangeChannelIncomeOwner` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeChannelIncomeOwner"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class ChangeChannelShowAdPermissions(BaleMethod):
    """RPC method `ChangeChannelShowAdPermissions` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeChannelShowAdPermissions"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    show_ads: Optional[Any] = Field(None, alias="2")
    time_restrict: Optional[Any] = Field(None, alias="3")
    category_filter: Optional[Any] = Field(None, alias="4")

class ChangeStatusDialogAdOrder(BaleMethod):
    """RPC method `ChangeStatusDialogAdOrder` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeStatusDialogAdOrder"
    __returning__ = BaleObject

class ChangeUserDataState(BaleMethod):
    """RPC method `ChangeUserDataState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChangeUserDataState"
    __returning__ = BaleObject

    owner_id: Optional[int] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")
    reason: Optional[int] = Field(None, alias="3")

class ChannelIncomeGetCredit(BaleMethod):
    """RPC method `ChannelIncomeGetCredit` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChannelIncomeGetCredit"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class ChannelIncomeKifTransfer(BaleMethod):
    """RPC method `ChannelIncomeKifTransfer` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChannelIncomeKifTransfer"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    pay_type: Optional[int] = Field(None, alias="2")
    iban: Optional[Any] = Field(None, alias="3")

class ChannelIncomePayment(BaleMethod):
    """RPC method `ChannelIncomePayment` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ChannelIncomePayment"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    pay_type: Optional[int] = Field(None, alias="2")
    iban: Optional[Any] = Field(None, alias="3")

class ConvertIncome(BaleMethod):
    """RPC method `ConvertIncome` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ConvertIncome"
    __returning__ = BaleObject

class CreateAd(BaleMethod):
    """RPC method `CreateAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateAd"
    __returning__ = BaleObject

    ad_data: Optional[Any] = Field(None, alias="1")
    price: Optional[int] = Field(None, alias="2")
    deposit_tracking_id: Optional[Any] = Field(None, alias="3")
    payment_method: Optional[int] = Field(None, alias="4")
    payment_date: Optional[Any] = Field(None, alias="5")
    is_pin_banner: Optional[Any] = Field(None, alias="6")
    base_price: Optional[Any] = Field(None, alias="7")

class CreateAndStartChannelAd(BaleMethod):
    """RPC method `CreateAndStartChannelAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateAndStartChannelAd"
    __returning__ = BaleObject

    title: Optional[str] = Field(None, alias="1")
    description: Optional[str] = Field(None, alias="2")
    link: Optional[str] = Field(None, alias="3")
    platform: Optional[int] = Field(None, alias="4")
    view_count: Optional[int] = Field(None, alias="5")
    click_count: Optional[int] = Field(None, alias="6")
    start_time: Optional[int] = Field(None, alias="7")

class CreateAutomatedAudience(BaleMethod):
    """RPC method `CreateAutomatedAudience` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateAutomatedAudience"
    __returning__ = BaleObject

    definition: Optional[Any] = Field(None, alias="1")
    single: Optional[Any] = Field(None, alias="2")
    random_groups: Optional[Any] = Field(None, alias="3")

class CreateBaleDialogCustomAd(BaleMethod):
    """RPC method `CreateBaleDialogCustomAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateBaleDialogCustomAd"
    __returning__ = BaleObject

    pic: Optional[str] = Field(None, alias="1")
    title: Optional[str] = Field(None, alias="2")
    description: Optional[str] = Field(None, alias="3")
    link: Optional[str] = Field(None, alias="4")
    platform: Optional[int] = Field(None, alias="5")

class CreateBonusCode(BaleMethod):
    """RPC method `CreateBonusCode` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateBonusCode"
    __returning__ = BaleObject

    data: Optional[Any] = Field(None, alias="1")
    auto_generate: Optional[bool] = Field(None, alias="2")

class CreateChannelIncomeFactor(BaleMethod):
    """RPC method `CreateChannelIncomeFactor` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateChannelIncomeFactor"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    year: Optional[int] = Field(None, alias="2")
    month: Optional[int] = Field(None, alias="3")

class CreateCustomCampaignPackage(BaleMethod):
    """RPC method `CreateCustomCampaignPackage` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "CreateCustomCampaignPackage"
    __returning__ = BaleObject

    user_id: Optional[int] = Field(None, alias="1")
    audience_id: Optional[int] = Field(None, alias="6")
    base_credit: Optional[int] = Field(None, alias="2")
    credit_expire_days: Optional[int] = Field(None, alias="3")
    campaign_daily_capacity: Optional[int] = Field(None, alias="4")
    allowed_concurrent_campaign: Optional[int] = Field(None, alias="5")
    campaign_view_coef: Optional[int] = Field(None, alias="7")
    campaign_click_coef: Optional[int] = Field(None, alias="8")

class DeleteCustomIncome(BaleMethod):
    """RPC method `DeleteCustomIncome` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "DeleteCustomIncome"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")

class EditAccount(BaleMethod):
    """RPC method `EditAccount` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "EditAccount"
    __returning__ = BaleObject

    account: Optional[Any] = Field(None, alias="1")
    is_restore_expired_credit: Optional[bool] = Field(None, alias="2")
    deposit_tracking_id: Optional[Any] = Field(None, alias="3")
    payment_date: Optional[Any] = Field(None, alias="4")

class EditAd(BaleMethod):
    """RPC method `EditAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "EditAd"
    __returning__ = BaleObject

    ad: Optional[Any] = Field(None, alias="1")

class EditCampaignAd(BaleMethod):
    """RPC method `EditCampaignAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "EditCampaignAd"
    __returning__ = BaleObject

    ad: Optional[Any] = Field(None, alias="1")

class EditCampaignContent(BaleMethod):
    """RPC method `EditCampaignContent` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "EditCampaignContent"
    __returning__ = BaleObject

    campaign: Optional[Any] = Field(None, alias="1")

class EstimateChannelSponsoredIncome(BaleMethod):
    """RPC method `EstimateChannelSponsoredIncome` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "EstimateChannelSponsoredIncome"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class FinishAd(BaleMethod):
    """RPC method `FinishAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "FinishAd"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")

class FinishAdV2(BaleMethod):
    """RPC method `FinishAdV2` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "FinishAdV2"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")

class FinishChannelAd(BaleMethod):
    """RPC method `FinishChannelAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "FinishChannelAd"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")

class GetAccountData(BaleMethod):
    """RPC method `GetAccountData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAccountData"
    __returning__ = BaleObject

    owner_id: Optional[int] = Field(None, alias="1")

class GetAccounts(BaleMethod):
    """RPC method `GetAccounts` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAccounts"
    __returning__ = BaleObject

    page_data: Optional[Any] = Field(None, alias="1")

class GetAccountsByState(BaleMethod):
    """RPC method `GetAccountsByState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAccountsByState"
    __returning__ = BaleObject

    state: Optional[int] = Field(None, alias="1")
    page_data: Optional[Any] = Field(None, alias="2")

class GetActiveAds(BaleMethod):
    """RPC method `GetActiveAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetActiveAds"
    __returning__ = BaleObject

class GetActiveChannelAds(BaleMethod):
    """RPC method `GetActiveChannelAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetActiveChannelAds"
    __returning__ = BaleObject

class GetAdData(BaleMethod):
    """RPC method `GetAdData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdData"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")

class GetAdDetail(BaleMethod):
    """RPC method `GetAdDetail` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdDetail"
    __returning__ = BaleObject

    title: Optional[str] = Field(None, alias="1")
    from_: Optional[int] = Field(None, alias="2")
    to: Optional[int] = Field(None, alias="3")

class GetAdProvider(BaleMethod):
    """RPC method `GetAdProvider` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdProvider"
    __returning__ = BaleObject

class GetAdReport(BaleMethod):
    """RPC method `GetAdReport` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdReport"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")

class GetAdReportV2(BaleMethod):
    """RPC method `GetAdReportV2` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdReportV2"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")

class GetAdsBySpotAndPlatform(BaleMethod):
    """RPC method `GetAdsBySpotAndPlatform` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdsBySpotAndPlatform"
    __returning__ = BaleObject

    spot: Optional[int] = Field(None, alias="1")
    peer_id: Optional[Any] = Field(None, alias="2")

class GetAdsByStateAndSpot(BaleMethod):
    """RPC method `GetAdsByStateAndSpot` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAdsByStateAndSpot"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")
    spot: Optional[int] = Field(None, alias="3")

class GetAllChannelIncomesFactor(BaleMethod):
    """RPC method `GetAllChannelIncomesFactor` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAllChannelIncomesFactor"
    __returning__ = BaleObject

    year: Optional[int] = Field(None, alias="1")
    month: Optional[int] = Field(None, alias="2")

class GetAllPaymentHistory(BaleMethod):
    """RPC method `GetAllPaymentHistory` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAllPaymentHistory"
    __returning__ = BaleObject

    start_date: Optional[int] = Field(None, alias="1")
    end_date: Optional[int] = Field(None, alias="2")

class GetAvailableCampaignStartDate(BaleMethod):
    """RPC method `GetAvailableCampaignStartDate` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAvailableCampaignStartDate"
    __returning__ = BaleObject

class GetAwaitingToShowAds(BaleMethod):
    """RPC method `GetAwaitingToShowAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAwaitingToShowAds"
    __returning__ = BaleObject

class GetAwaitingToShowChannelAds(BaleMethod):
    """RPC method `GetAwaitingToShowChannelAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetAwaitingToShowChannelAds"
    __returning__ = BaleObject

class GetBaleCustomAd(BaleMethod):
    """RPC method `GetBaleCustomAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetBaleCustomAd"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")

class GetBonusCodeData(BaleMethod):
    """RPC method `GetBonusCodeData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetBonusCodeData"
    __returning__ = BaleObject

    code: Optional[str] = Field(None, alias="1")

class GetBonusCodes(BaleMethod):
    """RPC method `GetBonusCodes` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetBonusCodes"
    __returning__ = BaleObject

    page_data: Optional[Any] = Field(None, alias="1")

class GetBusinessAds(BaleMethod):
    """RPC method `GetBusinessAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetBusinessAds"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")

class GetBusinessLicenses(BaleMethod):
    """RPC method `GetBusinessLicenses` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetBusinessLicenses"
    __returning__ = BaleObject

    user_id: Optional[int] = Field(None, alias="1")
    status: Optional[int] = Field(None, alias="2")
    paging_data: Optional[Any] = Field(None, alias="3")

class GetBusinessLicensesByPeer(BaleMethod):
    """RPC method `GetBusinessLicensesByPeer` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetBusinessLicensesByPeer"
    __returning__ = BaleObject

    link: Optional[str] = Field(None, alias="1")
    owner_id: Optional[int] = Field(None, alias="2")

class GetCRMIssues(BaleMethod):
    """RPC method `GetCRMIssues` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCRMIssues"
    __returning__ = BaleObject

    user_issue: Optional[Any] = Field(None, alias="1")
    all_issue: Optional[Any] = Field(None, alias="2")

class GetCampaignAds(BaleMethod):
    """RPC method `GetCampaignAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCampaignAds"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")

class GetCampaignContentById(BaleMethod):
    """RPC method `GetCampaignContentById` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCampaignContentById"
    __returning__ = BaleObject

    campaign_id: Optional[str] = Field(None, alias="1")

class GetCampaignContents(BaleMethod):
    """RPC method `GetCampaignContents` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCampaignContents"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    state: Optional[int] = Field(None, alias="2")

class GetCampaignData(BaleMethod):
    """RPC method `GetCampaignData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCampaignData"
    __returning__ = BaleObject

    campaign_id: Optional[str] = Field(None, alias="1")

class GetChannelAds(BaleMethod):
    """RPC method `GetChannelAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelAds"
    __returning__ = BaleObject

class GetChannelEarnMoneyInfo(BaleMethod):
    """RPC method `GetChannelEarnMoneyInfo` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelEarnMoneyInfo"
    __returning__ = BaleObject

class GetChannelEarnMoneyStatus(BaleMethod):
    """RPC method `GetChannelEarnMoneyStatus` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelEarnMoneyStatus"
    __returning__ = BaleObject

class GetChannelGraphReport(BaleMethod):
    """RPC method `GetChannelGraphReport` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelGraphReport"
    __returning__ = BaleObject

class GetChannelIncomeReport(BaleMethod):
    """RPC method `GetChannelIncomeReport` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelIncomeReport"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class GetChannelOwnerBankInformation(BaleMethod):
    """RPC method `GetChannelOwnerBankInformation` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelOwnerBankInformation"
    __returning__ = BaleObject

    channel_id: Optional[Any] = Field(None, alias="1")

class GetChannelShowAdCategoryFilter(BaleMethod):
    """RPC method `GetChannelShowAdCategoryFilter` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelShowAdCategoryFilter"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class GetChannelShowAdPermissions(BaleMethod):
    """RPC method `GetChannelShowAdPermissions` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelShowAdPermissions"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class GetChannelShowAdTimeRestrict(BaleMethod):
    """RPC method `GetChannelShowAdTimeRestrict` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelShowAdTimeRestrict"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")

class GetChannelSponsoredIncomeReport(BaleMethod):
    """RPC method `GetChannelSponsoredIncomeReport` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelSponsoredIncomeReport"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    start_time: Optional[int] = Field(None, alias="2")
    end_time: Optional[int] = Field(None, alias="3")

class GetChannelUndepositedIncomes(BaleMethod):
    """RPC method `GetChannelUndepositedIncomes` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelUndepositedIncomes"
    __returning__ = BaleObject

    year: Optional[int] = Field(None, alias="1")
    month: Optional[int] = Field(None, alias="2")

class GetChannelsViewReport(BaleMethod):
    """RPC method `GetChannelsViewReport` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetChannelsViewReport"
    __returning__ = BaleObject

    start_time: Optional[int] = Field(None, alias="2")
    end_time: Optional[int] = Field(None, alias="3")

class GetConfig(BaleMethod):
    """RPC method `GetConfig` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetConfig"
    __returning__ = BaleObject

class GetCreditHistory(BaleMethod):
    """RPC method `GetCreditHistory` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCreditHistory"
    __returning__ = BaleObject

    owner_id: Optional[int] = Field(None, alias="1")
    start_time: Optional[int] = Field(None, alias="2")
    end_time: Optional[int] = Field(None, alias="3")

class GetCreditableAccounts(BaleMethod):
    """RPC method `GetCreditableAccounts` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCreditableAccounts"
    __returning__ = BaleObject

    page_data: Optional[Any] = Field(None, alias="1")

class GetCustomIncomes(BaleMethod):
    """RPC method `GetCustomIncomes` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetCustomIncomes"
    __returning__ = BaleObject

    start_time: Optional[int] = Field(None, alias="1")
    end_time: Optional[int] = Field(None, alias="2")

class GetDialogAdOrderDetails(BaleMethod):
    """RPC method `GetDialogAdOrderDetails` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetDialogAdOrderDetails"
    __returning__ = BaleObject

class GetDialogAdOrderPaymentToken(BaleMethod):
    """RPC method `GetDialogAdOrderPaymentToken` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetDialogAdOrderPaymentToken"
    __returning__ = BaleObject

class GetFactorEligibleAds(BaleMethod):
    """RPC method `GetFactorEligibleAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetFactorEligibleAds"
    __returning__ = BaleObject

    t_begin: Optional[int] = Field(None, alias="1")
    t_end: Optional[int] = Field(None, alias="2")

class GetInvoiceContent(BaleMethod):
    """RPC method `GetInvoiceContent` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetInvoiceContent"
    __returning__ = BaleObject

    invoice_request_id: Optional[str] = Field(None, alias="1")

class GetLegalOrgChannels(BaleMethod):
    """RPC method `GetLegalOrgChannels` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetLegalOrgChannels"
    __returning__ = BaleObject

class GetMyContactPopularChannels(BaleMethod):
    """RPC method `GetMyContactPopularChannels` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetMyContactPopularChannels"
    __returning__ = BaleObject

class GetOnBoardingChannels(BaleMethod):
    """RPC method `GetOnBoardingChannels` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetOnBoardingChannels"
    __returning__ = BaleObject

class GetOnboardingPeers(BaleMethod):
    """RPC method `GetOnboardingPeers` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetOnboardingPeers"
    __returning__ = BaleObject

class GetOnboardingPosts(BaleMethod):
    """RPC method `GetOnboardingPosts` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetOnboardingPosts"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")

class GetOnboardingSpotData(BaleMethod):
    """RPC method `GetOnboardingSpotData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetOnboardingSpotData"
    __returning__ = BaleObject

    onboarding_spot: Optional[int] = Field(None, alias="1")
    suggested_peer_type: Optional[int] = Field(None, alias="2")

class GetOwnerIdByPhone(BaleMethod):
    """RPC method `GetOwnerIdByPhone` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetOwnerIdByPhone"
    __returning__ = BaleObject

    phone_number: Optional[str] = Field(None, alias="1")

class GetPaidAdsByTime(BaleMethod):
    """RPC method `GetPaidAdsByTime` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetPaidAdsByTime"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    start_time: Optional[int] = Field(None, alias="4")
    end_time: Optional[int] = Field(None, alias="5")

class GetPaymentData(BaleMethod):
    """RPC method `GetPaymentData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetPaymentData"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")

class GetPendingBusinessLicenses(BaleMethod):
    """RPC method `GetPendingBusinessLicenses` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetPendingBusinessLicenses"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")

class GetPeriodCapacityData(BaleMethod):
    """RPC method `GetPeriodCapacityData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetPeriodCapacityData"
    __returning__ = BaleObject

    begin_date: Optional[int] = Field(None, alias="1")
    end_date: Optional[int] = Field(None, alias="2")

class GetUserAds(BaleMethod):
    """RPC method `GetUserAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetUserAds"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    user_id: Optional[int] = Field(None, alias="2")

class GetUserAuthData(BaleMethod):
    """RPC method `GetUserAuthData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetUserAuthData"
    __returning__ = BaleObject

    channel_id: Optional[Any] = Field(None, alias="1")

class GetUserCampaigns(BaleMethod):
    """RPC method `GetUserCampaigns` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetUserCampaigns"
    __returning__ = BaleObject

    paging_data: Optional[Any] = Field(None, alias="1")
    user_id: Optional[int] = Field(None, alias="2")

class GetUserOnboardingScenario(BaleMethod):
    """RPC method `GetUserOnboardingScenario` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetUserOnboardingScenario"
    __returning__ = BaleObject

class GetUserStatus(BaleMethod):
    """RPC method `GetUserStatus` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetUserStatus"
    __returning__ = BaleObject

class GetUsersAuthDataByState(BaleMethod):
    """RPC method `GetUsersAuthDataByState` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetUsersAuthDataByState"
    __returning__ = BaleObject

    state: Optional[int] = Field(None, alias="1")

class GetVODContents(BaleMethod):
    """RPC method `GetVODContents` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "GetVODContents"
    __returning__ = BaleObject

class MergeCustomIncomeRecords(BaleMethod):
    """RPC method `MergeCustomIncomeRecords` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "MergeCustomIncomeRecords"
    __returning__ = BaleObject

    custom_income_ids: Optional[List[str]] = Field(None, alias="1")

class MergeIncreaseCreditRecords(BaleMethod):
    """RPC method `MergeIncreaseCreditRecords` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "MergeIncreaseCreditRecords"
    __returning__ = BaleObject

    increase_credit_ids: Optional[List[str]] = Field(None, alias="1")

class ModifyCapacity(BaleMethod):
    """RPC method `ModifyCapacity` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "ModifyCapacity"
    __returning__ = BaleObject

    date: Optional[int] = Field(None, alias="1")
    val: Optional[int] = Field(None, alias="2")

class RegisterForEarnMoney(BaleMethod):
    """RPC method `RegisterForEarnMoney` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "RegisterForEarnMoney"
    __returning__ = BaleObject

class RetryFailedAutoSentInvoice(BaleMethod):
    """RPC method `RetryFailedAutoSentInvoice` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "RetryFailedAutoSentInvoice"
    __returning__ = BaleObject

    failed_invoice_request_id: Optional[str] = Field(None, alias="1")

class SendAdminMessage(BaleMethod):
    """RPC method `SendAdminMessage` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SendAdminMessage"
    __returning__ = BaleObject

    receiver: Optional[int] = Field(None, alias="1")
    message_text: Optional[str] = Field(None, alias="2")
    file_id: Optional[int] = Field(None, alias="3")
    file_name: Optional[str] = Field(None, alias="4")

class SendFactorMessage(BaleMethod):
    """RPC method `SendFactorMessage` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SendFactorMessage"
    __returning__ = BaleObject

    channel_id: Optional[int] = Field(None, alias="1")
    message_text: Optional[str] = Field(None, alias="2")
    file_id: Optional[int] = Field(None, alias="3")
    file_name: Optional[str] = Field(None, alias="4")
    year: Optional[int] = Field(None, alias="5")
    month: Optional[int] = Field(None, alias="6")

class SendInvoiceForPaymentHistoryRecord(BaleMethod):
    """RPC method `SendInvoiceForPaymentHistoryRecord` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SendInvoiceForPaymentHistoryRecord"
    __returning__ = BaleObject

    record_id: Optional[str] = Field(None, alias="1")
    deposit_tracking_id: Optional[Any] = Field(None, alias="2")
    payment_history_type: Optional[int] = Field(None, alias="3")

class SendLegalOrgChannelIncome(BaleMethod):
    """RPC method `SendLegalOrgChannelIncome` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SendLegalOrgChannelIncome"
    __returning__ = BaleObject

    channel_id: Optional[int] = Field(None, alias="1")

class SetAdTarget(BaleMethod):
    """RPC method `SetAdTarget` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetAdTarget"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")
    targeting: Optional[Any] = Field(None, alias="2")

class SetCapacityMaxViews(BaleMethod):
    """RPC method `SetCapacityMaxViews` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetCapacityMaxViews"
    __returning__ = BaleObject

    data: Optional[List[Any]] = Field(None, alias="1")
    spot: Optional[int] = Field(None, alias="2")

class SetChannelIncomeSharePercent(BaleMethod):
    """RPC method `SetChannelIncomeSharePercent` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetChannelIncomeSharePercent"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    percent: Optional[int] = Field(None, alias="2")

class SetChannelInvoiceInfo(BaleMethod):
    """RPC method `SetChannelInvoiceInfo` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetChannelInvoiceInfo"
    __returning__ = BaleObject

    peer_id: Optional[Any] = Field(None, alias="1")
    national_code: Optional[str] = Field(None, alias="2")
    address: Optional[str] = Field(None, alias="3")
    postal_code: Optional[str] = Field(None, alias="4")
    name: Optional[str] = Field(None, alias="5")
    tag1: Optional[int] = Field(None, alias="6")
    tag2: Optional[int] = Field(None, alias="7")
    birth_date: Optional[str] = Field(None, alias="8")

class SetChannelOwnerBankInformation(BaleMethod):
    """RPC method `SetChannelOwnerBankInformation` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetChannelOwnerBankInformation"
    __returning__ = BaleObject

    channel_id: Optional[Any] = Field(None, alias="1")
    national_code: Optional[str] = Field(None, alias="2")
    birth_date: Optional[str] = Field(None, alias="3")
    address: Optional[str] = Field(None, alias="4")
    postal_code: Optional[str] = Field(None, alias="5")
    melli_account_number: Optional[str] = Field(None, alias="6")

class SetOnBoardingChannels(BaleMethod):
    """RPC method `SetOnBoardingChannels` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetOnBoardingChannels"
    __returning__ = BaleObject

    channels: Optional[List[Any]] = Field(None, alias="1")

class SetUserAuthData(BaleMethod):
    """RPC method `SetUserAuthData` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SetUserAuthData"
    __returning__ = BaleObject

    channel_id: Optional[Any] = Field(None, alias="1")
    national_code: Optional[str] = Field(None, alias="2")
    birth_date: Optional[str] = Field(None, alias="3")
    address: Optional[str] = Field(None, alias="4")
    postal_code: Optional[str] = Field(None, alias="5")
    melli_account_number: Optional[str] = Field(None, alias="6")

class StartAd(BaleMethod):
    """RPC method `StartAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "StartAd"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")
    start_time: Optional[int] = Field(None, alias="2")
    platform: Optional[int] = Field(None, alias="3")
    auto_finish: Optional[bool] = Field(None, alias="4")

class StartBaleCustomAd(BaleMethod):
    """RPC method `StartBaleCustomAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "StartBaleCustomAd"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")
    platform: Optional[int] = Field(None, alias="2")
    pic: Optional[str] = Field(None, alias="3")
    title: Optional[str] = Field(None, alias="4")
    description: Optional[str] = Field(None, alias="5")
    link: Optional[str] = Field(None, alias="6")
    start_time: Optional[int] = Field(None, alias="7")
    view_count: Optional[int] = Field(None, alias="8")
    click_count: Optional[int] = Field(None, alias="9")

class StartChannelAdFromOrder(BaleMethod):
    """RPC method `StartChannelAdFromOrder` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "StartChannelAdFromOrder"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")
    title: Optional[str] = Field(None, alias="2")
    description: Optional[str] = Field(None, alias="3")
    link: Optional[str] = Field(None, alias="4")
    start_time: Optional[int] = Field(None, alias="5")
    view_count: Optional[int] = Field(None, alias="6")
    click_count: Optional[int] = Field(None, alias="7")
    platform: Optional[int] = Field(None, alias="8")

class StartFromOrder(BaleMethod):
    """RPC method `StartFromOrder` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "StartFromOrder"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")
    platform: Optional[int] = Field(None, alias="2")
    pic: Optional[str] = Field(None, alias="3")
    title: Optional[str] = Field(None, alias="4")
    description: Optional[str] = Field(None, alias="5")
    link: Optional[str] = Field(None, alias="6")
    start_time: Optional[int] = Field(None, alias="7")
    view_count: Optional[int] = Field(None, alias="8")
    click_count: Optional[int] = Field(None, alias="9")

class StopAllBaleCustomAds(BaleMethod):
    """RPC method `StopAllBaleCustomAds` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "StopAllBaleCustomAds"
    __returning__ = BaleObject

class SubmitChannelAdOrder(BaleMethod):
    """RPC method `SubmitChannelAdOrder` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SubmitChannelAdOrder"
    __returning__ = BaleObject

    order: Optional[Any] = Field(None, alias="1")

class SubmitDialogAdOrder(BaleMethod):
    """RPC method `SubmitDialogAdOrder` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SubmitDialogAdOrder"
    __returning__ = BaleObject

class SubmitPhotoForBaleCustomAd(BaleMethod):
    """RPC method `SubmitPhotoForBaleCustomAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "SubmitPhotoForBaleCustomAd"
    __returning__ = BaleObject

    ad_id: Optional[str] = Field(None, alias="1")
    pic: Optional[str] = Field(None, alias="2")

class UpdateBusinessAd(BaleMethod):
    """RPC method `UpdateBusinessAd` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "UpdateBusinessAd"
    __returning__ = BaleObject

    updated_ad: Optional[Any] = Field(None, alias="1")

class UpdateCRMIssue(BaleMethod):
    """RPC method `UpdateCRMIssue` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "UpdateCRMIssue"
    __returning__ = BaleObject

    add_issue: Optional[Any] = Field(None, alias="1")
    add_comment: Optional[Any] = Field(None, alias="2")
    resolve_issue: Optional[Any] = Field(None, alias="3")
    ignore_user: Optional[Any] = Field(None, alias="4")

class UpdateClick(BaleMethod):
    """RPC method `UpdateClick` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "UpdateClick"
    __returning__ = BaleObject

class UpdateGroupStatus(BaleMethod):
    """RPC method `UpdateGroupStatus` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "UpdateGroupStatus"
    __returning__ = BaleObject

class UpdateView(BaleMethod):
    """RPC method `UpdateView` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "UpdateView"
    __returning__ = BaleObject

class UploadFile(BaleMethod):
    """RPC method `UploadFile` on service `Services.ADVERTISEMENT`."""

    __service__ = Services.ADVERTISEMENT.value
    __method__ = "UploadFile"
    __returning__ = BaleObject

    content: Optional[bytes] = Field(None, alias="1")
    file_type: Optional[str] = Field(None, alias="2")
    filename: Optional[str] = Field(None, alias="3")

__all__ = (
    "AddCustomIncome",
    "BuildAudienceQuery",
    "CalculatePrice",
    "ChangeAccountState",
    "ChangeAdState",
    "ChangeBonusCodeState",
    "ChangeBusinessLicenseState",
    "ChangeCampaignContentState",
    "ChangeCampaignState",
    "ChangeChannelIncomeOwner",
    "ChangeChannelShowAdPermissions",
    "ChangeStatusDialogAdOrder",
    "ChangeUserDataState",
    "ChannelIncomeGetCredit",
    "ChannelIncomeKifTransfer",
    "ChannelIncomePayment",
    "ConvertIncome",
    "CreateAd",
    "CreateAndStartChannelAd",
    "CreateAutomatedAudience",
    "CreateBaleDialogCustomAd",
    "CreateBonusCode",
    "CreateChannelIncomeFactor",
    "CreateCustomCampaignPackage",
    "DeleteCustomIncome",
    "EditAccount",
    "EditAd",
    "EditCampaignAd",
    "EditCampaignContent",
    "EstimateChannelSponsoredIncome",
    "FinishAd",
    "FinishAdV2",
    "FinishChannelAd",
    "GetAccountData",
    "GetAccounts",
    "GetAccountsByState",
    "GetActiveAds",
    "GetActiveChannelAds",
    "GetAdData",
    "GetAdDetail",
    "GetAdProvider",
    "GetAdReport",
    "GetAdReportV2",
    "GetAdsBySpotAndPlatform",
    "GetAdsByStateAndSpot",
    "GetAllChannelIncomesFactor",
    "GetAllPaymentHistory",
    "GetAvailableCampaignStartDate",
    "GetAwaitingToShowAds",
    "GetAwaitingToShowChannelAds",
    "GetBaleCustomAd",
    "GetBonusCodeData",
    "GetBonusCodes",
    "GetBusinessAds",
    "GetBusinessLicenses",
    "GetBusinessLicensesByPeer",
    "GetCRMIssues",
    "GetCampaignAds",
    "GetCampaignContentById",
    "GetCampaignContents",
    "GetCampaignData",
    "GetChannelAds",
    "GetChannelEarnMoneyInfo",
    "GetChannelEarnMoneyStatus",
    "GetChannelGraphReport",
    "GetChannelIncomeReport",
    "GetChannelOwnerBankInformation",
    "GetChannelShowAdCategoryFilter",
    "GetChannelShowAdPermissions",
    "GetChannelShowAdTimeRestrict",
    "GetChannelSponsoredIncomeReport",
    "GetChannelUndepositedIncomes",
    "GetChannelsViewReport",
    "GetConfig",
    "GetCreditHistory",
    "GetCreditableAccounts",
    "GetCustomIncomes",
    "GetDialogAdOrderDetails",
    "GetDialogAdOrderPaymentToken",
    "GetFactorEligibleAds",
    "GetInvoiceContent",
    "GetLegalOrgChannels",
    "GetMyContactPopularChannels",
    "GetOnBoardingChannels",
    "GetOnboardingPeers",
    "GetOnboardingPosts",
    "GetOnboardingSpotData",
    "GetOwnerIdByPhone",
    "GetPaidAdsByTime",
    "GetPaymentData",
    "GetPendingBusinessLicenses",
    "GetPeriodCapacityData",
    "GetUserAds",
    "GetUserAuthData",
    "GetUserCampaigns",
    "GetUserOnboardingScenario",
    "GetUserStatus",
    "GetUsersAuthDataByState",
    "GetVODContents",
    "MergeCustomIncomeRecords",
    "MergeIncreaseCreditRecords",
    "ModifyCapacity",
    "RegisterForEarnMoney",
    "RetryFailedAutoSentInvoice",
    "SendAdminMessage",
    "SendFactorMessage",
    "SendInvoiceForPaymentHistoryRecord",
    "SendLegalOrgChannelIncome",
    "SetAdTarget",
    "SetCapacityMaxViews",
    "SetChannelIncomeSharePercent",
    "SetChannelInvoiceInfo",
    "SetChannelOwnerBankInformation",
    "SetOnBoardingChannels",
    "SetUserAuthData",
    "StartAd",
    "StartBaleCustomAd",
    "StartChannelAdFromOrder",
    "StartFromOrder",
    "StopAllBaleCustomAds",
    "SubmitChannelAdOrder",
    "SubmitDialogAdOrder",
    "SubmitPhotoForBaleCustomAd",
    "UpdateBusinessAd",
    "UpdateCRMIssue",
    "UpdateClick",
    "UpdateGroupStatus",
    "UpdateView",
    "UploadFile",
)
