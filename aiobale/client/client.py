from __future__ import annotations
from ..utils.text import smart_split_text

import asyncio
from dataclasses import dataclass, field
import io
import json
import pathlib
import signal
import sys
import time
import aiofiles
import os
from typing import (
    Any,
    AsyncContextManager,
    AsyncGenerator,
    BinaryIO,
    Callable,
    Coroutine,
    List,
    Literal,
    Optional,
    Set,
    Tuple,
    Type,
    Final,
    Union,
)
from types import TracebackType
from contextlib import asynccontextmanager, suppress

from .session import ActorTcpSession, AiohttpSession, BaseSession
from .session.actor_tcp import DEFAULT_ANDROID_ENDPOINTS
from ..exceptions import AiobaleError, BaleError
from ..utils import parse_jwt, generate_id, clean_grpc, extract_join_token
from ..utils.throttler import backoff_seconds, is_rate_limit_error
from ..methods import (
    SendMessage,
    BaleMethod,
    BaleType,
    StartPhoneAuth,
    ValidateCode,
    DeleteMessage,
    ForwardMessages,
    MessageRead,
    EditName,
    EditNickName,
    CheckNickName,
    UpdateMessage,
    ClearChat,
    DeleteChat,
    LoadHistory,
    SetOnline,
    PinMessage,
    UnPinMessages,
    LoadPinnedMessages,
    LoadDialogs,
    EditAbout,
    LoadFullUsers,
    LoadUsers,
    EditUserLocalName,
    BlockUser,
    UnblockUser,
    LoadBlockedUsers,
    SearchContact,
    ImportContacts,
    ResetContacts,
    RemoveContact,
    AddContact,
    GetContacts,
    SendReport,
    StopTyping,
    Typing,
    GetParameters,
    EditParameter,
    GetMessagesReactions,
    GetMessageReactionsList,
    MessageSetReaction,
    MessageRemoveReaction,
    GetMessagesViews,
    ValidatePassword,
    GetFullGroup,
    LoadMembers,
    CreateGroup,
    InviteUsers,
    EditGroupTitle,
    EditGroupAbout,
    SetRestriction,
    GetGroupInviteURL,
    RevokeInviteURL,
    LeaveGroup,
    TransferOwnership,
    RemoveUserAdmin,
    MakeUserAdmin,
    KickUser,
    RemoveUserAdmin,
    JoinGroup,
    JoinPublicGroup,
    PinGroupMessage,
    RemoveSinglePin,
    RemoveAllPins,
    GetPins,
    EditChannelUsername,
    SetMemberPermissions,
    GetMemberPermissions,
    SetGroupDefaultPermissions,
    GetBannedUsers,
    UnbanUser,
    GetGroupPreview,
    GetFileUrl,
    GetFileUploadUrl,
    GetMyKifpools,
    SendGiftPacketWithWallet,
    OpenGiftPacket,
    SignOut,
    UpvotePost,
    RevokeUpvotedPost,
    GetMessageUpvoters,
    AddStory,
    AddChannelStory,
    GetStories,
    GetAllStories,
    GetStoryById,
    ReactToStory,
    RemoveStory,
    GetViewers,
    LoadFolders,
    CreateFolder,
    CreateTopic,
    GetTopics,
    ArchiveDialogs,
    UnArchiveDialogs,
    PinDialogs,
    UnpinDialogs,
    SearchContent,
    SearchDialog,
    CreatePoll,
    Vote,
    GetPollResults,
    GetAuthSessions,
    TerminateSession,
    GetLinkPreview,
    LoadAvatars,
    AcceptCall,
    DiscardCall,
    GenerateCallLink,
    GetCallLinkDetails,
    GetCallLogs,
    DeleteCallLogs,
    GetCallState,
    GetGroupCall,
    GetOngoingCalls,
    InviteToCall,
    JoinGroupCall,
    LeaveGroupCall,
    MuteParticipant,
    RemoveParticipant,
    SendCallReaction,
    StartCall,
    StartGroupCall,
    TakeCallAction,
    ScheduleTask,
    ListTasks,
    ReScheduleTask,
    UnScheduleTask,
    ExecuteTaskNow,
    PeersWithScheduleTask,
    GetActiveSharedMedia,
    LoadMedia,
    GetLinkSummary,
    GetTranscript,
    LoadCategories,
    LoadFeedMessages,
    LoadCategoryFeedMessages,
    GetSimilarPosts,
    GetMyUpvotes,
    SetPostInterest,
    GetTopPeer,
    RemovePeer,
    LoadGroupAvatars,
    RemoveGroupAvatar,
    GetMenuButton,
    GetMiniAppUrl,
    GetBillMenu,
    GetSavedBills,
    GetBillHistory,
    InquiryBill,
    GetAvailableCharges,
    GetInternetBundleList,
    GetBalance,
    GetFixIncomeBalance,
    GetCredit,
    GetTickers,
    GetDepth,
    GetSavedGifs,
    AddGif,
    RemoveGif,
    LoadOwnStickers,
    LoadStickerCollection,
    AddStickerPack,
    RemoveStickerPack,
    SearchMedia,
    SearchMembers,
    GetChannelTopHashtags,
    RecommendPeer,
    SearchMarket,
    SearchMarketPopular,
    GetUserAccounts,
    GetUserTags,
    LoadTransactions,
    ReceiveMessageStream,
    CancelMessageStream,
    GetPassportInfo,
    HasPassportInfo,
    GetPassportGroupList,
    CheckPasswordSet,
    GetDiff,
    GetRoutesStates,
    GetInlineBotResults,
    GetBotInfo,
    GetBots,
    GetChannelRecommendations,
    GetGroupsRecommendation,
    GetRelatedChannels,
    GetRelatedGroups,
    SubscribeToThreadUpdates,
    UnsubscribeFromThreadUpdates,
    GetCategorizedBots,
    GetBotsByCategory,
    GetHomePage,
    GetBotPage,
    SendGoldGiftPacket,
    OpenGoldGiftPacket,
    GetUserOrganizationInfo,
    GetUserOrganizationalContacts,
)
from ..types import (
    MessageContent,
    ClientData,
    Peer,
    Chat,
    TextMessage,
    DocumentMessage,
    UserAuth,
    IntValue,
    Message,
    InfoMessage,
    StringValue,
    OtherMessage,
    MessageData,
    QuotedMessage,
    PeerData,
    InfoPeer,
    FullUser,
    User,
    ContactData,
    Report,
    PeerReport,
    MessageReport,
    ExtKeyValue,
    MessageReactions,
    ReactionData,
    Reaction,
    MessageViews,
    FullGroup,
    ShortPeer,
    Member,
    Condition,
    BoolValue,
    Permissions,
    BanData,
    FileInfo,
    FileURL,
    FileInput,
    FileUploadInfo,
    FileDetails,
    SendTypeModel,
    MessageCaption,
    Thumbnail,
    VideoExt,
    VoiceExt,
    AudioExt,
    PhotoExt,
    DocumentsExt,
    UpdateBody,
    Request,
    GiftPacket,
    InlineKeyboardMarkup,
    TemplateMessage,
    Upvote,
    TextStory,
    TextStoryConfig,
    MediaStory,
    QuotedStory,
    StoryItem,
    ChannelStoryItem,
    StoryViewer,
)
from ..types.responses import (
    MessageResponse,
    PhoneAuthResponse,
    ValidateCodeResponse,
    DefaultResponse,
    NickNameAvailable,
    HistoryResponse,
    DialogResponse,
    FullUsersResponse,
    UsersResponse,
    BlockedUsersResponse,
    ContactResponse,
    ContactsResponse,
    ParametersResponse,
    ReactionsResponse,
    ReactionListResponse,
    ReactionSentResponse,
    ViewsResponse,
    FullGroupResponse,
    MembersResponse,
    GroupCreatedResponse,
    InviteResponse,
    InviteURLResponse,
    JoinedGroupResponse,
    GetPinsResponse,
    MemberPermissionsResponse,
    BannedUsersResponse,
    FileURLResponse,
    WalletResponse,
    PacketResponse,
    UpvoteResponse,
    UpvotersResponse,
    StoryIdResponse,
    StoriesResponse,
    AllStoriesResponse,
    StoryDetailsResponse,
    StoryViewersResponse,
)
from ..enums import (
    ChatType,
    PeerType,
    SendCodeType,
    ListLoadMode,
    PeerSource,
    ReportKind,
    TypingMode,
    Restriction,
    GroupType,
    SendType,
    GivingType,
    AuthErrors,
)
from ..dispatcher.dispatcher import Dispatcher
from ..logger import logger
from .auth_cli import PhoneLoginCLI


LifespanType = Callable[["Client"], AsyncContextManager[None]]
DEFAULT_SESSION: Final[pathlib.Path] = pathlib.Path("./session.bale")

# --- Global registry of clients ---
_CLIENTS: Set["Client"] = set()
_SIGNAL_HANDLERS_INSTALLED: bool = False


def _install_global_signal_handlers(loop):
    global _SIGNAL_HANDLERS_INSTALLED
    if _SIGNAL_HANDLERS_INSTALLED:
        return
    _SIGNAL_HANDLERS_INSTALLED = True

    async def _shutdown_all():
        logger.info("Signal received, stopping all clients...")
        await asyncio.gather(
            *(c.stop() for c in list(_CLIENTS)), return_exceptions=True
        )
        loop.stop()

    def _schedule_shutdown():
        asyncio.ensure_future(_shutdown_all(), loop=loop)

    if sys.platform != "win32":
        for sig in (signal.SIGINT, signal.SIGTERM):
            try:
                loop.add_signal_handler(sig, _schedule_shutdown)
            except NotImplementedError:
                logger.warning(f"Signal {sig} handler not implemented.")
    else:

        def win_handler(sig, frame):
            loop.call_soon_threadsafe(_schedule_shutdown)

        signal.signal(signal.SIGINT, win_handler)
        signal.signal(signal.SIGTERM, win_handler)


@dataclass
class IgnoredUpdates:
    event_type: str
    targets: List[Any] = field(default_factory=list)


@asynccontextmanager
async def default_lifespan(client: Client):
    yield


class Client:
    """
    Main interface for interacting with the Bale API.

    ----

    This class manages the session, dispatches updates, and provides core context
    for sending and receiving messages. It acts as the entry point to most high-level
    API functionality.

    .. warning::

        Improper or abusive use of this client — such as spamming, unauthorized automation,
        or violating platform rules — can result in account suspension or permanent bans.
        Always follow Bale’s official API usage policies.

    A :class:Client instance can be initialized with an optional :class:Dispatcher object.
    While the dispatcher is not required, it must be provided if you intend to handle incoming updates.
    You may also optionally provide a session file or a custom session backend.
    If none is given, a default Aiohttp-based session will be used.

    If a token is not found in the session file, authentication falls back to the CLI login flow.

    Internally, the client binds the session to itself and loads authentication tokens,
    metadata, and user context if available.

    Most timestamp values returned by the API (such as message time, update time, etc.)
    are in milliseconds since the UNIX epoch.

    .. note::

        When working with datetime objects in Python, divide these values by 1000
        before converting with `datetime.fromtimestamp()` or related utilities.

    In the Bale protocol, the concept of a "group" encompasses both regular groups and
    broadcast channels. They are distinguished by specific internal flags but are
    represented uniformly in API responses.

    .. note::

        You can safely create a client instance even if you don't have a valid session yet.
        The CLI login flow will guide you through the authentication process interactively.

    """

    def __init__(
        self,
        dispatcher: Optional[Dispatcher] = None,
        session_file: Optional[Union[str, pathlib.Path]] = DEFAULT_SESSION,
        session: Optional[BaseSession] = None,
        lifespan: Optional[LifespanType] = None,
        proxy: Optional[str] = None,
        user_agent: Optional[str] = None,
        show_update_errors: bool = False,
        token: Optional[str] = None,
        phone_number: Optional[Union[str, int]] = None,
        rate_limit: Optional[float] = None,
        auto_backoff: bool = True,
        transport: Literal["web", "android"] = "web",
    ):
        if transport not in ("web", "android"):
            raise ValueError("transport must be 'web' or 'android'")
        if transport == "android" and session is None:
            from .session.actor_tcp import DEFAULT_ANDROID_USER_AGENT

            sf_path = pathlib.Path(session_file) if session_file else None
            if sf_path is not None and sf_path.exists():
                try:
                    session = ActorTcpSession.load_session(
                        sf_path, proxy=proxy, user_agent=user_agent
                    )
                except Exception:
                    session = ActorTcpSession(
                        proxy=proxy,
                        user_agent=user_agent or DEFAULT_ANDROID_USER_AGENT,
                    )
            else:
                session = ActorTcpSession(
                    proxy=proxy,
                    user_agent=user_agent or DEFAULT_ANDROID_USER_AGENT,
                )

        if session is None:
            session = AiohttpSession(
                user_agent=user_agent,
                proxy=proxy,
                show_update_errors=show_update_errors,
            )

        session._bind_client(self)
        self.session: BaseSession = session
        self.dispatcher: Optional[Dispatcher] = dispatcher
        self._lifespan: LifespanType = lifespan or default_lifespan
        self._proxy = proxy
        self._user_agent = user_agent
        self.transport: Literal["web", "android"] = transport
        self._rate_limit = rate_limit
        self._auto_backoff = auto_backoff
        self._rate_lock = asyncio.Lock()
        self._last_rpc_at = 0.0

        self._ping_task = None
        self._ping_id = 0
        self._lock = asyncio.Lock()
        self._tasks = set()
        self._stopped = False
        self._ignored_messages = IgnoredUpdates(event_type="message")
        self._conversations: Dict[int, Any] = {}

        if session_file is None:
            self.__session_file = None
        elif isinstance(session_file, (str, pathlib.Path)):
            path = pathlib.Path(session_file)
            if path.suffix.lower() != ".bale":
                path = path.with_suffix(".bale")
            self.__session_file = path.resolve()
        elif isinstance(session_file, bytes):
            path = pathlib.Path(DEFAULT_SESSION)
            if path.suffix.lower() != ".bale":
                path = path.with_suffix(".bale")
            path = path.resolve()
            path.write_bytes(session_file)
            self.__session_file = path
        else:
            raise TypeError("session_file must be str, Path, bytes or None")

        self.phone_number: Optional[Union[str, int]] = phone_number
        self.__token = token
        self._me = None

        if self.__token:
            try:
                self._me = self._check_token(None)
            except Exception:
                pass
        else:
            self._add_token_via_file()

        _CLIENTS.add(self)

    @property
    def token(self) -> str:
        """
        Returns the currently loaded authentication token for the session.

        This token is required for making authorized API requests. It is either
        loaded from the session file or obtained during the interactive login flow.
        """
        return self.__token

    @property
    def me(self) -> ClientData:
        """
        Returns information about the authenticated user.

        This includes details such as user ID and other metadata
        returned from the Bale API after successful login.
        """
        return self._me

    @property
    def id(self) -> Optional[int]:
        """
        Returns the numeric ID of the authenticated user, or None if not yet authenticated.

        Equivalent to `client.me.id`. Useful as a shortcut for user identification
        in event handling and API interactions.
        """
        return self._me.id if self._me else None

    @property
    def session_file(self) -> pathlib.Path:
        return self.__session_file

    @property
    def session_name(self) -> str:
        return self.__session_file.stem

    def _create_task(self, coro: Coroutine):
        task = asyncio.create_task(coro)
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return task

    def _write_session_content(self, content: bytes) -> None:
        if not self.__session_file:
            return
        self.__session_file.parent.mkdir(parents=True, exist_ok=True)
        self.__session_file.write_bytes(content)

    def _get_session_content(self) -> Optional[bytes]:
        if self.__session_file and self.__session_file.exists():
            return self.__session_file.read_bytes()
        return None

    def _parse_session_content(self, data: bytes) -> ValidateCodeResponse:
        decoded = self.session.decoder(clean_grpc(data))
        model = ValidateCodeResponse.model_validate(decoded)

        self.__token = model.jwt.value
        self._me = self._check_token(model.user)

        return model

    def _add_token_via_file(self) -> bool:
        content = self._get_session_content()
        if content is None:
            return False

        self._parse_session_content(content)
        return True

    async def _ensure_token_exists(self) -> None:
        if self.__token is None:
            if not self._add_token_via_file():
                if not sys.stdin.isatty():
                    raise AiobaleError(
                        "Authentication token is required, but interactive login "
                        "is not supported in non-interactive/headless environments."
                    )
                auth_cli = PhoneLoginCLI(self)
                await auth_cli.start()

    ANDROID_ENDPOINTS: Final[Tuple[Tuple[str, int, str], ...]] = DEFAULT_ANDROID_ENDPOINTS

    async def __call__(self, method: BaleMethod[BaleType]):
        max_attempts = 3 if self._auto_backoff else 1
        for attempt in range(1, max_attempts + 1):
            if self._rate_limit and self._rate_limit > 0:
                async with self._rate_lock:
                    now = time.monotonic()
                    wait = self._rate_limit - (now - self._last_rpc_at)
                    if wait > 0:
                        await asyncio.sleep(wait)
                    self._last_rpc_at = time.monotonic()

            try:
                if not self.session.running:
                    await self._ensure_token_exists()
                    return await self.session.post(
                        method=method, just_bale_type=True, token=self.__token
                    )
                return await self.session.make_request(method)
            except Exception as exc:
                if (
                    attempt < max_attempts
                    and self._auto_backoff
                    and is_rate_limit_error(exc)
                ):
                    await asyncio.sleep(backoff_seconds(attempt))
                    continue
                raise

    async def _cleanup_session(self):
        if self.session and not self.session.is_closed():
            await self.session.close()

        if self._ping_task:
            self._ping_task.cancel()
            with suppress(asyncio.CancelledError):
                await self._ping_task
            self._ping_task = None

    async def _send_ping(self):
        async with self._lock:
            if self.session.is_closed():
                return

            self._ping_id += 1
            ping_id = self._ping_id
            request = Request(ping=IntValue(value=ping_id))
            payload = request.model_dump(exclude_none=True, by_alias=True)
            data = self.session.encoder(payload)

            try:
                await self.session.send_bytes(data, f"ping_{ping_id}")
            except RuntimeError:
                logger.warning(f"Ping failed. Closing session to trigger restart. (Client: {self.id})")
                await self._cleanup_session()

    async def _ping_loop(self, interval=5):
        try:
            while True:
                await asyncio.sleep(interval)
                await self._send_ping()
        except asyncio.CancelledError:
            logger.info(f"Ping loop cancelled. (Client: {self.id})")
        except Exception as e:
            logger.error(f"Unexpected error in ping loop (Client: {self.id}): {e}")
            await self._cleanup_session()

    async def _safe_listen(self):
        try:
            await self.session._listen()
        except Exception as e:
            logger.error(f"Listen failed (Client: {self.id}): {e}")
            await self._cleanup_session()

    async def start(
        self,
        run_in_background: bool = False,
        signal_handling: bool = True,
        phone_number: Optional[Union[str, int]] = None,
    ):
        if phone_number is not None:
            self.phone_number = phone_number
        """
        Starts the client session and begins listening for events.
        Args:
            run_in_background (bool, optional): If True, starts listening in a background task;
                otherwise, listens in the current coroutine. Defaults to False.
        Raises:
            BaleError: If the server returns an error during connection or handshake.
            AiobaleError: For client-side errors such as invalid token or session issues.
        Returns:
            None
        This method ensures the authentication token exists, connects to the server, performs the handshake,
        and starts listening for incoming events. Use `run_in_background=True` to keep listening without blocking
        the current coroutine.
        """
        self._stopped = False
        if self.transport != "android":
            await self._ensure_token_exists()

        loop = asyncio.get_running_loop()
        if signal_handling:
            _install_global_signal_handlers(loop)

        async with self._lifespan(self):
            try:
                while not self._stopped:
                    await self._cleanup_session()

                    async with self._lock:
                        try:
                            logger.info(f"Trying to connect... (Client: {self.id})")
                            if self.transport == "android" and isinstance(self.session, ActorTcpSession):
                                await self.session.ensure_encrypted_session()
                                if self.__session_file is not None:
                                    self.session.save_session(self.__session_file)
                                self.session.start_keepalive()
                                listen_task = self.session.start_listening()
                            else:
                                await self.session.connect(self.__token)
                                await self.session.handshake_request()
                                self._ping_task = self._create_task(self._ping_loop())
                                listen_task = self._create_task(self._safe_listen())
                            logger.info(f"Connected successfully. (Client: {self.id})")
                        except Exception as e:
                            logger.error(f"Connection failed (Client: {self.id}): {e}")
                            await asyncio.sleep(5)
                            continue

                    if run_in_background:
                        return
                    else:
                        try:
                            await listen_task
                        except asyncio.CancelledError:
                            logger.info(f"Listening task cancelled (Client: {self.id}).")
                            break

            except KeyboardInterrupt:
                logger.info(f"KeyboardInterrupt received, stopping client (Client: {self.id})...")
                await self.stop()
            except Exception as e:
                logger.error(f"Unhandled exception in start (Client: {self.id}): {e}")
                await self.stop()
                raise
            finally:
                if self in _CLIENTS:
                    _CLIENTS.remove(self)

    async def stop(self):
        """
        Gracefully stops the client by closing the associated session.

        This method ensures that all resources tied to the session are properly
        released. It should be called when the client is no longer needed to
        prevent resource leaks.
        """
        if self._stopped:
            return

        self._stopped = True
        logger.info(f"Stopping client (Client: {self.id})...")

        if self._ping_task:
            self._ping_task.cancel()
            with suppress(asyncio.CancelledError):
                await self._ping_task
            self._ping_task = None

        for task in list(self._tasks):
            task.cancel()

        for task in list(self._tasks):
            with suppress(asyncio.CancelledError):
                await task

        await self._cleanup_session()
        logger.info(f"Client stopped cleanly (Client: {self.id}).")

    async def _run_async(self):
        await self.start()
        await self.stop()

    def run(self):
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = None

        if loop and loop.is_running():
            return self._run_async()
        else:
            asyncio.run(self._run_async())

    def _should_ignore(self, event_type: str, event: Any) -> bool:
        if event_type == "message":
            message_id = getattr(event, "message_id", None)
            if message_id in self._ignored_messages.targets:
                self._ignored_messages.targets.remove(message_id)
                return True
            return False

        return False

    def _register_conversation(self, conversation: Any) -> None:
        if not hasattr(self, "_conversations") or self._conversations is None:
            self._conversations = {}
        self._conversations[conversation.chat_id] = conversation

    def _unregister_conversation(self, conversation: Any) -> None:
        if hasattr(self, "_conversations") and self._conversations is not None:
            if self._conversations.get(conversation.chat_id) is conversation:
                self._conversations.pop(conversation.chat_id, None)

    def conversation(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.PRIVATE,
        timeout: Optional[float] = None,
    ):
        from .conversation import Conversation
        return Conversation(self, chat_id=chat_id, chat_type=chat_type, timeout=timeout)

    async def iter_messages(
        self,
        chat_id: int,
        chat_type: Optional[ChatType] = None,
        limit: Optional[int] = None,
        offset_date: int = -1,
        chunk_size: int = 50,
        load_mode: ListLoadMode = ListLoadMode.BACKWARD,
    ) -> AsyncGenerator[Message, None]:
        """
        Asynchronously iterates over the message history of a chat.

        Args:
            chat_id (int): Target chat ID.
            chat_type (Optional[ChatType]): Chat type (defaults to ChatType.PRIVATE).
            limit (Optional[int]): Maximum total messages to yield. If None, yields until end.
            offset_date (int): Starting date offset. Defaults to -1 (latest).
            chunk_size (int): Number of messages loaded per API request. Defaults to 50.
            load_mode (ListLoadMode): History load direction (BACKWARD or FORWARD).

        Yields:
            Message: Message instances from history.
        """
        if chat_type is None:
            chat_type = ChatType.PRIVATE

        yielded = 0
        current_offset = offset_date
        seen_ids = set()

        while True:
            fetch_count = chunk_size if limit is None else min(chunk_size, limit - yielded)
            if fetch_count <= 0:
                break

            messages = await self.load_history(
                chat_id=chat_id,
                chat_type=chat_type,
                limit=fetch_count,
                offset_date=current_offset,
                load_mode=load_mode,
            )

            if not messages:
                break

            new_in_batch = 0
            for msg in messages:
                if msg.message_id in seen_ids:
                    continue
                seen_ids.add(msg.message_id)
                new_in_batch += 1
                yield msg
                yielded += 1
                if limit is not None and yielded >= limit:
                    return

            if new_in_batch == 0:
                break

            if load_mode == ListLoadMode.BACKWARD:
                oldest_date = min(m.date for m in messages if m.date)
                if oldest_date == current_offset:
                    break
                current_offset = oldest_date
            else:
                newest_date = max(m.date for m in messages if m.date)
                if newest_date == current_offset:
                    break
                current_offset = newest_date

    async def handle_update(self, update: UpdateBody) -> None:
        """
        Handle a single incoming update event from the Bale API.

        This method processes the incoming `UpdateBody`, extracts the current event,
        and dispatches it to the associated dispatcher, if available. Messages sent by
        the client itself are ignored.

        Args:
            update (UpdateBody): The incoming update payload received from the API.

        Returns:
            None
        """
        if update.body is None:
            return

        event_info = update.body.current_event
        if not event_info:
            return

        event_type, event = event_info

        if self._should_ignore(event_type, event):
            return

        conversations = getattr(self, "_conversations", None)
        if (
            conversations
            and event_type == "message"
            and hasattr(event, "chat")
            and getattr(event.chat, "id", None) in conversations
        ):
            conv = conversations[event.chat.id]
            if not conv.is_closed():
                conv.put_message(event)

        if self.dispatcher is not None:
            await self.dispatcher.dispatch(event_type, event, client=self)

    @classmethod
    async def __download_file_binary_io(
        cls, destination: BinaryIO, seek: bool, stream: AsyncGenerator[bytes, None]
    ) -> BinaryIO:
        async for chunk in stream:
            destination.write(chunk)
            destination.flush()
        if seek is True:
            destination.seek(0)
        return destination

    @classmethod
    async def __download_file(
        cls, destination: Union[str, pathlib.Path], stream: AsyncGenerator[bytes, None]
    ) -> None:
        async with aiofiles.open(destination, "wb") as f:
            async for chunk in stream:
                await f.write(chunk)

    async def __aenter__(self) -> Client:
        await self.start(True)
        return self

    async def __aexit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc_value: Optional[BaseException],
        traceback: Optional[TracebackType],
    ) -> None:
        await self.session.close()

    def _check_token(self, user: Optional[UserAuth] = None) -> ClientData:
        token = self.__token
        result = parse_jwt(token)
        if not result:
            raise AiobaleError("Not a valid jwt token")

        data, _ = result
        if "payload" not in data:
            raise AiobaleError("Wrong jwt payload")

        if user is not None:
            data["payload"]["user"] = user
        elif "user" not in data["payload"]:
            user_id = data["payload"].get("userId") or data["payload"].get("id") or 0
            data["payload"]["user"] = UserAuth(id=user_id)

        return ClientData.model_validate(data["payload"])

    async def start_phone_auth(
        self,
        phone_number: int,
        code_type: Optional[SendCodeType] = SendCodeType.DEFAULT,
        device_title: Optional[str] = None,
        device_hash: Optional[str] = None,
        api_key: str = "C28D46DC4C3A7A26564BFCC48B929086A95C93C98E789A19847BEE8627DE4E7D",
        app_id: Optional[int] = None,
    ) -> Union[PhoneAuthResponse, AuthErrors]:
        """
        Initiates phone authentication by sending a code to the specified phone number.

        Args:
            phone_number (int): The phone number to authenticate.
            code_type (Optional[aiobale.enums.SendCodeType], optional): Type of code to send. Defaults to SendCodeType.DEFAULT.
            device_hash (Optional[str], optional): Unique device UUID for this session. Generated automatically via `uuid4()` when omitted.

        Returns:
            aiobale.types.responses.PhoneAuthResponse: Contains transaction hash and other authentication details.

        Raises:
            BaleError: If the server returns an error during authentication.
            AiobaleError: If the phone number is banned or other client-side errors occur.
        """
        import uuid

        if app_id is None:
            app_id = 1 if self.transport == "android" else 4
        if device_title is None:
            if self.transport == "android":
                from .session.actor_tcp import (
                    DEFAULT_ANDROID_DEVICE_MODEL,
                    DEFAULT_ANDROID_OS_TYPE,
                    DEFAULT_ANDROID_OS_VERSION,
                )

                model = getattr(self.session, "device_model", DEFAULT_ANDROID_DEVICE_MODEL)
                os_type = getattr(self.session, "os_type", DEFAULT_ANDROID_OS_TYPE)
                os_version = getattr(self.session, "os_version", DEFAULT_ANDROID_OS_VERSION)
                device_title = f"{model}, {os_type} {os_version}"
            else:
                from .session.base import default_web_user_agent, derive_web_device_title

                effective_ua = (
                    self._user_agent
                    or getattr(self.session, "user_agent", None)
                    or default_web_user_agent()
                )
                device_title = derive_web_device_title(effective_ua)
        if device_hash is None:
            sess_dh = getattr(self.session, "device_hash", None)
            if sess_dh:
                device_hash = sess_dh
            else:
                if not getattr(self, "_device_hash", None):
                    self._device_hash = str(uuid.uuid4())
                device_hash = self._device_hash
        call = StartPhoneAuth(
            phone_number=phone_number,
            app_id=app_id,
            app_key=api_key,
            device_hash=device_hash,
            device_title=device_title,
            send_code_type=code_type,
        )

        result: Union[str, PhoneAuthResponse] = await self.session.post(call)

        if isinstance(result, str):
            if result in [
                "phone number is blocked",
                "PHONE_NUMBER_TEMPORARY_BLOCKED",
            ]:
                return AuthErrors.NUMBER_BANNED
            elif result == "phone auth limit exceeded":
                return AuthErrors.RATE_LIMIT
            elif result == "PHONE_NUMBER_INVALID":
                return AuthErrors.INVALID
            else:
                return AuthErrors.UNKNOWN

        return result

    async def validate_code(
        self, code: str, transaction_hash: str
    ) -> Union[ValidateCodeResponse, AuthErrors]:
        """
        Validates the authentication code received via SMS or other means.

        Args:
            code (str): The code received for authentication.
            transaction_hash (str): The transaction hash from the login step.

        Returns:
            aiobale.types.responses.ValidateCodeResponse: Contains JWT token and user authentication data.

        Raises:
            BaleError: If the server returns an error during validation.
            AiobaleError: For invalid code, password requirement, or client-side errors.
        """
        call = ValidateCode(code=code, transaction_hash=transaction_hash)

        content = await self.session.post(call)
        if isinstance(content, str):
            if content == "PHONE_CODE_INVALID":
                return AuthErrors.WRONG_CODE
            elif content == "password needed for login":
                return AuthErrors.PASSWORD_NEEDED
            elif content == "PHONE_NUMBER_UNOCCUPIED":
                return AuthErrors.SIGN_UP_NEEDED
            else:
                return AuthErrors.UNKNOWN

        try:
            self._write_session_content(content)
            return self._parse_session_content(content)

        except Exception as e:
            raise AiobaleError("Error while parsing data.") from e

    async def validate_password(
        self, password: str, transaction_hash: str
    ) -> Union[AuthErrors, ValidateCodeResponse]:
        """
        Validates the password for two-factor authentication if required.

        Args:
            password (str): The password for authentication.
            transaction_hash (str): The transaction hash from the login step.

        Returns:
            aiobale.types.responses.ValidateCodeResponse: Contains JWT token and user authentication data.

        Raises:
            BaleError: If the server returns an error during validation.
            AiobaleError: For wrong password or client-side errors.
        """
        call = ValidatePassword(password=password, transaction_hash=transaction_hash)

        content = await self.session.post(call)
        if isinstance(content, str):
            if content == "wrong password":
                return AuthErrors.WRONG_PASSWORD
            else:
                return AuthErrors.UNKNOWN

        try:
            self._write_session_content(content)
            return self._parse_session_content(content)

        except Exception as e:
            raise AiobaleError("Error while parsing data.") from e

    async def sign_out(self, delete_session: bool = True) -> None:
        """
        Signs out the current user and optionally deletes the session file.

        This method sends a sign-out request to the server, stops the client session,
        and if requested, deletes the local session file from disk.

        Args:
            delete_session (bool, optional): Whether to delete the local session file after sign out.
                Defaults to True.

        Raises:
            OSError: If the session file deletion fails due to an OS-level error.
            Exception: Any unexpected exceptions during stopping the client or file deletion.
        """
        call = SignOut()
        await self.session.post(call, just_bale_type=True, token=self.__token)
        await self.stop()

        if (
            delete_session
            and self.__session_file
            and os.path.exists(self.__session_file)
        ):
            try:
                os.remove(self.__session_file)
                logger.info(
                    f"Session file '{self.__session_file}' deleted successfully."
                )
            except Exception as e:
                logger.error(f"Failed to delete session file (Client: {self.id}): {e}")

    async def send_message(
        self,
        text: str,
        chat_id: int,
        chat_type: ChatType,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        message_id: Optional[int] = None,
        auto_split: bool = False,
        max_split_length: int = 4000,
        as_file_if_too_long: bool = False,
        file_name: str = "message.txt",
    ) -> Union[Message, List[Message]]:
        """
        Sends a text message to a specified chat.

        Args:
            text (str): The message text to send.
            chat_id (int): The target chat ID.
            chat_type (aiobale.enums.ChatType): The type of chat (private, group, etc.).
            reply_to (Optional[aiobale.types.Message or aiobale.types.InfoMessage], optional): Message to reply to. Defaults to None.
            message_id (Optional[int], optional): Custom message ID. Defaults to None.

        Returns:
            aiobale.types.Message: The sent message object.

        Raises:
            BaleError: If the server returns an error during sending.
            AiobaleError: For client-side errors.
        """
        # Option 1: Send as document file if too long
        if as_file_if_too_long and len(text) > max_split_length:
            file_bytes = io.BytesIO(text.encode("utf-8"))
            file_bytes.name = file_name
            return await self.send_document(
                file=file_bytes,
                chat_id=chat_id,
                chat_type=chat_type,
                caption=f"📄 {file_name} ({len(text)} characters)",
                reply_to=reply_to,
                reply_markup=reply_markup,
            )

        # Option 2: Split automatically into multiple sequential messages
        if auto_split and len(text) > max_split_length:
            chunks = smart_split_text(text, max_length=max_split_length)
            sent_messages: List[Message] = []
            for i, chunk in enumerate(chunks):
                chunk_reply = reply_to if i == 0 else None
                chunk_markup = reply_markup if i == len(chunks) - 1 else None
                msg = await self.send_message(
                    text=chunk,
                    chat_id=chat_id,
                    chat_type=chat_type,
                    reply_markup=chunk_markup,
                    reply_to=chunk_reply,
                    auto_split=False,
                )
                if isinstance(msg, list):
                    sent_messages.extend(msg)
                else:
                    sent_messages.append(msg)
            return sent_messages

        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        message_id = message_id or generate_id()
        self._ignored_messages.targets.append(message_id)

        content = MessageContent(text=TextMessage(value=text))

        if reply_markup:
            markup_obj = self._build_inline_keyboard(reply_markup)
            content = MessageContent(
                bot_message=TemplateMessage(
                    message=content, inline_keyboard_markup=markup_obj
                )
            )

        if reply_to is not None:
            reply_to = self._ensure_info_message(reply_to)

        call = SendMessage(
            peer=peer,
            message_id=message_id,
            content=content,
            reply_to=reply_to,
            chat=chat,
        )

        try:
            result: MessageResponse = await self(call)
            return result.message
        except BaleError as e:
            if chat_type == ChatType.PRIVATE and "InvalidArgument" in str(e):
                bot_chat = self._build_chat(chat_id, ChatType.BOT)
                bot_call = SendMessage(
                    peer=peer,
                    message_id=generate_id(),
                    content=content,
                    reply_to=reply_to,
                    chat=bot_chat,
                )
                result = await self(bot_call)
                return result.message
            raise

    def _normalize_peer_id(self, peer: Any) -> int:
        if isinstance(peer, int):
            return peer
        if hasattr(peer, "id") and peer.id is not None:
            return int(peer.id)
        if isinstance(peer, str) and peer.isdigit():
            return int(peer)
        raise TypeError(f"Cannot resolve peer id from {type(peer).__name__}: {peer}")

    def _normalize_users_list(self, users: Any) -> List[int]:
        if users is None:
            return []
        if isinstance(users, (int, str)) and not isinstance(users, (list, tuple, set)):
            return [self._normalize_peer_id(users)]
        if hasattr(users, "id") and not isinstance(users, (list, tuple, set)):
            return [self._normalize_peer_id(users)]
        if isinstance(users, (list, tuple, set)):
            return [self._normalize_peer_id(u) for u in users]
        raise TypeError(f"Invalid users argument: {type(users).__name__} ({users})")

    def _resolve_peer_type(self, chat_type: ChatType) -> PeerType:
        """
        Resolves the PeerType based on the given ChatType.

        Args:
            chat_type (aiobale.enums.ChatType): The chat type.

        Returns:
            aiobale.enums.PeerType: The resolved peer type.
        """
        if chat_type == ChatType.UNKNOWN:
            return PeerType.UNKNOWN
        elif chat_type in (ChatType.PRIVATE, ChatType.BOT):
            return PeerType.PRIVATE
        return PeerType.GROUP

    def _build_inline_keyboard(self, markup: Any) -> Optional[InlineKeyboardMarkup]:
        if markup is None:
            return None
        if isinstance(markup, InlineKeyboardMarkup):
            return markup
        if hasattr(markup, "as_markup"):
            markup = markup.as_markup()
        if isinstance(markup, (list, dict)):
            return InlineKeyboardMarkup.model_validate(markup)
        return None

    def _resolve_peer(self, chat: Chat) -> Peer:
        """
        Converts a Chat object to a Peer object.

        Args:
            chat (aiobale.types.Chat): The chat object.

        Returns:
            aiobale.types.Peer: The corresponding peer object.
        """
        peer_type = self._resolve_peer_type(chat.type)
        return Peer(id=chat.id, type=peer_type)

    async def edit_caption(
        self,
        caption: str,
        message_id: int,
        chat_id: int,
        chat_type: ChatType,
        document: Optional[DocumentMessage] = None,
    ) -> DefaultResponse:
        """
        Edits the caption of an existing media message (photo, video, document, etc.).

        Args:
            caption (str): The new caption text.
            message_id (int): The ID of the message to edit.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.
            document (Optional[aiobale.types.DocumentMessage]): Existing document content.
                If not provided, the client attempts to resolve it from recent chat history.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the update operation.

        Raises:
            BaleError: If the server returns an error during editing.
            AiobaleError: If the message cannot be resolved or is not a media message.
        """
        peer_type = self._resolve_peer_type(chat_type)
        peer = Peer(type=peer_type, id=chat_id)

        doc_to_use = document
        if doc_to_use is None:
            # Try to resolve message from recent chat history
            history = await self.load_history(chat_id=chat_id, chat_type=chat_type, limit=50)
            for msg in history:
                if msg.message_id == message_id:
                    if msg.content and msg.content.document:
                        doc_to_use = msg.content.document
                    break

        if doc_to_use is None:
            raise AiobaleError(
                f"Could not find media message with ID {message_id} in chat {chat_id} to edit its caption. "
                "Provide the 'document' parameter explicitly."
            )

        sanitized_doc = doc_to_use.with_caption(caption)
        content = MessageContent(document=sanitized_doc)
        call = UpdateMessage(peer=peer, message_id=message_id, updated_message=content)
        return await self(call)

    async def edit_message(
        self,
        text: str,
        message_id: int,
        chat_id: int,
        chat_type: ChatType,
        is_caption: bool = False,
        document: Optional[DocumentMessage] = None,
    ) -> DefaultResponse:
        """
        Edits the content of an existing message. Supports text messages and automatically
        falls back to editing media captions if the target message contains media.

        Args:
            text (str): The new message text or caption.
            message_id (int): The ID of the message to edit.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.
            is_caption (bool, optional): If True, directly edits media caption. Defaults to False.
            document (Optional[aiobale.types.DocumentMessage], optional): Document object if known.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error during editing.
            AiobaleError: For client-side errors.
        """
        if is_caption or document is not None:
            return await self.edit_caption(
                caption=text,
                message_id=message_id,
                chat_id=chat_id,
                chat_type=chat_type,
                document=document,
            )

        peer_type = self._resolve_peer_type(chat_type)
        peer = Peer(type=peer_type, id=chat_id)
        content = MessageContent(text=TextMessage(value=text))
        call = UpdateMessage(peer=peer, message_id=message_id, updated_message=content)

        try:
            return await self(call)
        except BaleError as e:
            err_msg = str(e).lower()
            if "cannot replace media message with text" in err_msg or "updatemessagedenied" in err_msg:
                return await self.edit_caption(
                    caption=text,
                    message_id=message_id,
                    chat_id=chat_id,
                    chat_type=chat_type,
                    document=document,
                )
            raise

    async def delete_messages(
        self,
        message_ids: List[int],
        message_dates: List[int],
        chat_id: int,
        chat_type: ChatType,
        just_me: Optional[bool] = False,
    ) -> DefaultResponse:
        """
        Deletes multiple messages from a chat.

        Args:
            message_ids (List[int]): List of message IDs to delete.
            message_dates (List[int]): List of corresponding message dates.
            chat_id (int): The chat ID containing the messages.
            chat_type (aiobale.enums.ChatType): The type of chat.
            just_me (Optional[bool], optional): If True, deletes only for the current user. Defaults to False.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the delete operation.

        Raises:
            BaleError: If the server returns an error during deletion.
            AiobaleError: If input lists are empty or for other client-side errors.
        """
        if not message_ids or not message_dates:
            raise AiobaleError("`message_ids` or `message_dates` can not be empty")

        peer_type = self._resolve_peer_type(chat_type)
        peer = Peer(type=peer_type, id=chat_id)

        call = DeleteMessage(
            peer=peer,
            message_ids=message_ids,
            dates=message_dates,
            just_me=IntValue(value=int(just_me)),
        )

        return await self(call)

    async def delete_message(
        self,
        message_id: int,
        message_date: int,
        chat_id: int,
        chat_type: ChatType,
        just_me: Optional[bool] = False,
    ) -> DefaultResponse:
        """
        Deletes a single message from a chat.

        Args:
            message_id (int): The ID of the message to delete.
            message_date (int): The date of the message.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.
            just_me (Optional[bool], optional): If True, deletes only for the current user. Defaults to False.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the delete operation.

        Raises:
            BaleError: If the server returns an error during deletion.
            AiobaleError: For client-side errors.
        """
        return await self.delete_messages(
            message_ids=[message_id],
            message_dates=[message_date],
            chat_id=chat_id,
            chat_type=chat_type,
            just_me=just_me,
        )

    async def forward_messages(
        self,
        messages: List[Union[Message, InfoMessage]],
        chat_id: int,
        chat_type: ChatType,
        new_ids: Optional[List[int]] = None,
    ) -> DefaultResponse:
        """
        Forwards multiple messages to another chat.

        Args:
            messages (List[aiobale.types.Message or aiobale.types.InfoMessage]): List of messages to forward.
            chat_id (int): The target chat ID.
            chat_type (aiobale.enums.ChatType): The type of target chat.
            new_ids (Optional[List[int]], optional): List of new message IDs for the forwarded messages. Defaults to None.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the forward operation.

        Raises:
            BaleError: If the server returns an error during forwarding.
            AiobaleError: If input lists are empty or mismatched, or for other client-side errors.
        """
        if not messages:
            raise AiobaleError("`messages` cannot be empty")

        if new_ids is None:
            new_ids = [generate_id() for _ in messages]

        if len(new_ids) != len(messages):
            raise AiobaleError("Mismatch between number of `new_ids` and `messages`")

        target_peer = Peer(type=self._resolve_peer_type(chat_type), id=chat_id)

        forwarded_messages = [self._ensure_info_message(msg) for msg in messages]

        call = ForwardMessages(
            peer=target_peer, message_ids=new_ids, forwarded_messages=forwarded_messages
        )

        return await self(call)

    def _ensure_info_message(
        self, message: Union[Message, InfoMessage], rewrite_date: bool = False
    ) -> InfoMessage:
        """
        Converts a Message object to an InfoMessage if necessary.

        Args:
            message (Union[aiobale.types.Message, aiobale.types.InfoMessage]): The message to ensure as InfoMessage.

        Returns:
            aiobale.types.InfoMessage: The InfoMessage representation of the input.

        Raises:
            AiobaleError: For client-side errors.
        """
        if isinstance(message, InfoMessage):
            if rewrite_date and isinstance(message.date, IntValue):
                message.date = message.date.value

            return message

        origin_peer = self._resolve_peer(message.chat)

        return InfoMessage(
            peer=origin_peer,
            message_id=message.message_id,
            date=message.date if rewrite_date else IntValue(value=message.date),
        )

    def _ensure_other_message(
        self,
        message: Union[Message, InfoMessage, OtherMessage],
        seq: Optional[int] = None,
    ) -> InfoMessage:
        """
        Converts a Message or InfoMessage to OtherMessage, optionally setting the sequence.

        Args:
            message (Union[aiobale.types.Message, aiobale.types.InfoMessage, aiobale.types.OtherMessage]): The message to convert.
            seq (Optional[int], optional): Sequence number to set. Defaults to None.

        Returns:
            aiobale.types.OtherMessage: The OtherMessage representation.

        Raises:
            AiobaleError: For client-side errors.
        """
        if isinstance(message, OtherMessage):
            if seq is not None:
                message.seq = seq

            return message

        return OtherMessage(message_id=message.message_id, date=message.date, seq=seq)

    async def forward_message(
        self,
        message: Union[Message, InfoMessage],
        chat_id: int,
        chat_type: ChatType,
        new_id: Optional[int] = None,
    ) -> DefaultResponse:
        """
        Forwards a single message to another chat.

        Args:
            message (Union[aiobale.types.Message, aiobale.types.InfoMessage]): The message to forward.
            chat_id (int): The target chat ID.
            chat_type (aiobale.enums.ChatType): The type of target chat.
            new_id (Optional[int], optional): New message ID for the forwarded message. Defaults to None.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the forward operation.

        Raises:
            BaleError: If the server returns an error during forwarding.
            AiobaleError: For client-side errors.
        """
        new_ids = [new_id] if new_id is not None else None

        return await self.forward_messages(
            messages=[message], chat_id=chat_id, chat_type=chat_type, new_ids=new_ids
        )

    async def seen_chat(self, chat_id: int, chat_type: ChatType) -> DefaultResponse:
        """
        Marks a chat as seen (read).

        Args:
            chat_id (int): The chat ID to mark as seen.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the seen operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer_type = self._resolve_peer_type(chat_type)
        peer = Peer(id=chat_id, type=peer_type)

        call = MessageRead(peer=peer)

        return await self(call)

    async def clear_chat(self, chat_id: int, chat_type: ChatType) -> DefaultResponse:
        """
        Clears all messages in a chat.

        Args:
            chat_id (int): The chat ID to clear.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the clear operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer_type = self._resolve_peer_type(chat_type)
        peer = Peer(id=chat_id, type=peer_type)

        call = ClearChat(peer=peer)

        return await self(call)

    async def delete_chat(self, chat_id: int, chat_type: ChatType) -> DefaultResponse:
        """
        Deletes a chat entirely.

        Args:
            chat_id (int): The chat ID to delete.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the delete operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer_type = self._resolve_peer_type(chat_type)
        peer = Peer(id=chat_id, type=peer_type)

        call = DeleteChat(peer=peer)

        return await self(call)

    async def load_history(
        self,
        chat_id: int,
        chat_type: ChatType,
        limit: int = 20,
        offset_date: int = -1,
        load_mode: ListLoadMode = ListLoadMode.BACKWARD,
    ) -> List[Message]:
        """
        Loads the message history for a chat.

        Args:
            chat_id (int): The chat ID to load history from.
            chat_type (aiobale.enums.ChatType): The type of chat.
            limit (int, optional): Number of messages to load. Defaults to 20.
            offset_date (int, optional): Date offset for pagination. Defaults to -1.
            load_mode (aiobale.enums.ListLoadMode, optional): Direction to load messages. Defaults to BACKWARD.

        Returns:
            List[aiobale.types.Message]: List of loaded messages.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        call = LoadHistory(
            peer=peer, offset_date=offset_date, load_mode=load_mode, limit=limit
        )

        result: HistoryResponse = await self(call)
        result.add_chat(chat)

        return self._resolve_list_messages(result.data)

    @staticmethod
    def _resolve_list_messages(
        data: List[Union[MessageData, QuotedMessage]],
    ) -> List[Message]:
        """
        Extracts Message objects from a list of MessageData or QuotedMessage.

        Args:
            data (List[Union[aiobale.types.MessageData, aiobale.types.QuotedMessage]]): The data to extract from.

        Returns:
            List[aiobale.types.Message]: List of Message objects.
        """
        return [item.message for item in data]

    async def pin_message(
        self,
        message_id: int,
        message_date: int,
        chat_id: int,
        chat_type: ChatType,
        just_me: bool = False,
    ) -> DefaultResponse:
        """
        Pins a message in a private chat.

        Args:
            message_id (int): The ID of the message to pin.
            message_date (int): The date of the message.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.
            just_me (bool, optional): If True, pins only for the current user. Defaults to False.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the pin operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        call = PinMessage(
            peer=peer,
            message=OtherMessage(message_id=message_id, date=message_date),
            just_me=just_me,
        )

        return await self(call)

    async def unpin_message(
        self, message_id: int, message_date: int, chat_id: int, chat_type: ChatType
    ) -> DefaultResponse:
        """
        Unpins a specific message in a private chat.

        Args:
            message_id (int): The ID of the message to unpin.
            message_date (int): The date of the message.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the unpin operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        call = UnPinMessages(
            peer=peer, messages=[OtherMessage(message_id=message_id, date=message_date)]
        )

        return await self(call)

    async def unpin_all(
        self,
        one_message_id: int,
        one_message_date: int,
        chat_id: int,
        chat_type: ChatType,
    ) -> DefaultResponse:
        """
        Unpins all messages in a private chat.

        Args:
            one_message_id (int): The ID of one pinned message (required by API).
            one_message_date (int): The date of the pinned message.
            chat_id (int): The chat ID.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the unpin all operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        call = UnPinMessages(
            peer=peer,
            messages=[OtherMessage(message_id=one_message_id, date=one_message_date)],
            all_messages=True,
        )

        return await self(call)

    async def load_pinned_messages(
        self, chat_id: int, chat_type: ChatType
    ) -> List[Message]:
        """
        Loads all pinned messages in a chat.

        Args:
            chat_id (int): The chat ID to load pinned messages from.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            List[aiobale.types.Message]: List of pinned messages.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        call = LoadPinnedMessages(peer=peer)

        result: HistoryResponse = await self(call)
        result.add_chat(chat)

        return self._resolve_list_messages(result.data)

    async def load_dialogs(
        self, limit: int = 40, offset_date: int = -1, exclude_pinned: bool = False
    ) -> List[PeerData]:
        """
        Loads the list of dialogs (chats) for the user.

        Args:
            limit (int, optional): Number of dialogs to load. Defaults to 40.
            offset_date (int, optional): Date offset for pagination. Defaults to -1.
            exclude_pinned (bool, optional): If True, excludes pinned dialogs. Defaults to False.

        Returns:
            List[aiobale.types.PeerData]: List of dialog data.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = LoadDialogs(
            offset_date=offset_date, limit=limit, exclude_pinned=exclude_pinned
        )

        result: DialogResponse = await self(call)
        return result.dialogs

    async def edit_name(self, name: str) -> DefaultResponse:
        """
        Edits the user's display name.

        Args:
            name (str): The new display name.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = EditName(name=name)
        return await self(call)

    async def check_username(self, username: str) -> bool:
        """
        Checks if a username is available.

        Args:
            username (str): The username to check.

        Returns:
            bool: True if available, False otherwise.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = CheckNickName(nick_name=username)

        result: NickNameAvailable = await self(call)
        return result.available

    async def edit_username(self, username: str) -> DefaultResponse:
        """
        Edits the user's username.

        Args:
            username (str): The new username.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = EditNickName(nick_name=StringValue(value=username))
        return await self(call)

    async def edit_about(self, about: str) -> DefaultResponse:
        """
        Edits the user's "about" section.

        Args:
            about (str): The new about text.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = EditAbout(about=StringValue(value=about))
        return await self(call)

    async def load_full_users(
        self, peers: List[Union[Peer, InfoPeer]]
    ) -> List[FullUser]:
        """
        Loads detailed information for a list of users or peers.

        Args:
            peers (List[Union[aiobale.types.Peer, aiobale.types.InfoPeer]]): List of Peer or InfoPeer objects to fetch details for.

        Returns:
            List[aiobale.types.FullUser]: List of FullUser objects containing detailed user information.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peers = [
            InfoPeer(id=peer.id, type=peer.type) if isinstance(peer, Peer) else peer
            for peer in peers
        ]

        call = LoadFullUsers(peers=peers)

        result: FullUsersResponse = await self(call)
        return result.data

    async def load_full_user(self, chat_id: int, chat_type: ChatType) -> FullUser:
        """
        Loads detailed information for a single user or peer.

        Args:
            chat_id (int): The ID of the user or peer.
            chat_type (aiobale.enums.ChatType): The type of chat (private, group, etc.).

        Returns:
            aiobale.types.FullUser: Detailed information about the user.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peers = [InfoPeer(id=chat_id, type=chat_type)]
        result = await self.load_full_users(peers=peers)
        return result[0]

    async def get_full_me(self) -> FullUser:
        """
        Loads detailed information for the current authenticated user.

        Args:
            None

        Returns:
            aiobale.types.FullUser: Detailed information about the current user.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        await self._ensure_token_exists()
        peers = [InfoPeer(id=self.id, type=ChatType.PRIVATE)]
        result = await self.load_full_users(peers=peers)
        return result[0]

    async def load_users(self, peers: List[Union[Peer, InfoPeer]]) -> List[User]:
        """
        Loads basic information for a list of users or peers.

        Args:
            peers (List[Union[aiobale.types.Peer, aiobale.types.InfoPeer]]): List of Peer or InfoPeer objects.

        Returns:
            List[aiobale.types.User]: List of User objects with basic information.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peers = [
            InfoPeer(id=peer.id, type=peer.type) if isinstance(peer, Peer) else peer
            for peer in peers
        ]

        call = LoadUsers(peers=peers)

        result: UsersResponse = await self(call)
        return result.data

    async def load_user(self, chat_id: int, chat_type: ChatType) -> User:
        """
        Loads basic information for a single user or peer.

        Args:
            chat_id (int): The ID of the user or peer.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            aiobale.types.User: Basic information about the user.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peers = [InfoPeer(id=chat_id, type=chat_type)]
        result = await self.load_users(peers=peers)
        return result[0]

    async def get_me(self) -> FullUser:
        """
        Loads basic information for the current authenticated user.

        Args:
            None

        Returns:
            aiobale.types.User: Basic information about the current user.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        await self._ensure_token_exists()
        peers = [InfoPeer(id=self.id, type=ChatType.PRIVATE)]
        result = await self.load_users(peers=peers)
        return result[0]

    async def edit_user_local_name(
        self, name: str, user_id: int, access_hash: int = 1
    ) -> DefaultResponse:
        """
        Edits the local name for a user in your contacts.

        Args:
            name (str): The new local name.
            user_id (int): The user ID to edit.
            access_hash (int, optional): Access hash for the user. Defaults to 1.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = EditUserLocalName(user_id=user_id, name=name, access_hash=access_hash)

        return await self(call)

    async def block_user(self, user_id: int) -> DefaultResponse:
        """
        Blocks a user, preventing them from contacting you.

        Args:
            user_id (int): The user ID to block.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the block operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        info_peer = InfoPeer(id=user_id, type=ChatType.PRIVATE)
        call = BlockUser(peer=info_peer)

        return await self(call)

    async def unblock_user(self, user_id: int) -> DefaultResponse:
        """
        Unblocks a previously blocked user.

        Args:
            user_id (int): The user ID to unblock.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the unblock operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        info_peer = InfoPeer(id=user_id, type=ChatType.PRIVATE)
        call = UnblockUser(peer=info_peer)

        return await self(call)

    async def load_blocked_users(self) -> List[InfoPeer]:
        """
        Loads the list of users you have blocked.

        Args:
            None

        Returns:
            List[aiobale.types.InfoPeer]: List of blocked users.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = LoadBlockedUsers()
        result: BlockedUsersResponse = await self(call)
        return result.users

    async def load_contacts(self) -> List[InfoPeer]:
        """
        Loads your contact list.

        Args:
            None

        Returns:
            List[aiobale.types.InfoPeer]: List of contacts.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = GetContacts()
        result: BannedUsersResponse = await self(call)
        return result.users

    async def search_contact(self, phone_number: str) -> Optional[InfoPeer]:
        """
        Searches for a contact by phone number.

        Args:
            phone_number (str): The phone number to search for.
                Phone number must be in international format, starting with the country code (without leading zero).
                For example: 989123456789 (country code 98 for Iran, then the rest of the number).

        Returns:
            Optional[aiobale.types.InfoPeer]: The found contact, or None if not found.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        phone_number = phone_number.replace("+", "")
        call = SearchContact(request=phone_number)

        result: ContactResponse = await self(call)
        return result.user

    async def search_username(self, username: str) -> ContactResponse:
        """
        Searches for a user, bot, group, or channel by username.

        Args:
            username (str): The username to search for.

        Returns:
            aiobale.types.responses.ContactResponse: The response containing the found contact.
                - If the username belongs to a user or bot, the result will be in the `user` field.
                - If the username belongs to a group or channel, the result will be in the `group` field.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = SearchContact(request=username)
        return await self(call)

    async def import_contacts(self, contacts: List[Tuple[int, str]]) -> List[InfoPeer]:
        """
        Imports a list of contacts into your account.

        Args:
            contacts (List[Tuple[int, str]]): List of tuples containing phone number and name.
            Phone numbers must be in international format, starting with the country code (without leading zero).
            For example: 989123456789 (country code 98 for Iran, then the rest of the number).

        Returns:
            List[aiobale.types.InfoPeer]: List of imported contacts.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        contacts = [
            ContactData(phone_number=contact[0], name=StringValue(value=contact[1]))
            for contact in contacts
        ]

        call = ImportContacts(phones=contacts)
        result: ContactsResponse = await self(call)
        return result.peers

    async def reset_contacts(self) -> DefaultResponse:
        """
        Removes all contacts from your account.

        Args:
            None

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the reset operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = ResetContacts()
        return await self(call)

    async def remove_contact(self, user_id: int) -> DefaultResponse:
        """
        Removes a contact from your account.

        Args:
            user_id (int): The user ID to remove.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the remove operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = RemoveContact(user_id=user_id)
        return await self(call)

    async def add_contact(self, user_id: int) -> DefaultResponse:
        """
        Adds a user to your contacts.

        Args:
            user_id (int): The user ID to add.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the add operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = AddContact(user_id=user_id)
        return await self(call)

    async def set_online(self, is_online: bool, timeout: int) -> DefaultResponse:
        """
        Sets your online status.

        Args:
            is_online (bool): True to set online, False to set offline.
            timeout (int): Timeout in seconds for online status.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = SetOnline(is_online=is_online, timeout=timeout)
        return await self(call)

    async def report_chat(
        self,
        chat_id: int,
        chat_type: ChatType,
        reason: Optional[str] = None,
        kind: ReportKind = ReportKind.SPAM,
    ) -> DefaultResponse:
        """
        Reports a chat for spam or other reasons.

        Args:
            chat_id (int): The chat ID to report.
            chat_type (aiobale.enums.ChatType): The type of chat.
            reason (Optional[str], optional): Description of the report. Defaults to None.
            kind (aiobale.enums.ReportKind, optional): Type of report. Defaults to SPAM.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the report operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer_report = PeerReport(
            source=PeerSource.DIALOGS, peer=Peer(id=chat_id, type=chat_type)
        )
        report = Report(kind=kind, description=reason, peer_report=peer_report)
        call = SendReport(report_body=report)
        return await self(call)

    async def report_messages(
        self,
        chat_id: int,
        chat_type: ChatType,
        messages: List[Union[Message, InfoMessage, OtherMessage]],
        reason: Optional[str] = None,
        kind: ReportKind = ReportKind.SPAM,
    ) -> DefaultResponse:
        """
        Reports one or more messages for spam or other reasons.

        Args:
            chat_id (int): The chat ID containing the messages.
            chat_type (aiobale.enums.ChatType): The type of chat.
            messages (List[Union[aiobale.types.Message, aiobale.types.InfoMessage, aiobale.types.OtherMessage]]): Messages to report.
            reason (Optional[str], optional): Description of the report. Defaults to None.
            kind (aiobale.enums.ReportKind, optional): Type of report. Defaults to SPAM.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the report operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        other_messages = [self._ensure_other_message(message) for message in messages]

        message_report = MessageReport(
            messages=other_messages, peer=Peer(id=chat_id, type=chat_type)
        )
        report = Report(kind=kind, description=reason, message_report=message_report)
        call = SendReport(report_body=report)
        return await self(call)

    async def report_message(
        self,
        chat_id: int,
        chat_type: ChatType,
        message: Union[Message, InfoMessage, OtherMessage],
        reason: Optional[str] = None,
        kind: ReportKind = ReportKind.SPAM,
    ) -> DefaultResponse:
        """
        Reports a single message for spam or other reasons.

        Args:
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.
            message (Union[aiobale.types.Message, aiobale.types.InfoMessage, aiobale.types.OtherMessage]): The message to report.
            reason (Optional[str], optional): Description of the report. Defaults to None.
            kind (aiobale.enums.ReportKind, optional): Type of report. Defaults to SPAM.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the report operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        return await self.report_messages(
            chat_id=chat_id,
            chat_type=chat_type,
            messages=[message],
            reason=reason,
            kind=kind,
        )

    async def start_typing(
        self,
        chat_id: int,
        chat_type: ChatType,
        typing_mode: TypingMode = TypingMode.TEXT,
    ) -> DefaultResponse:
        """
        Notifies the server that you are performing an action (typing, uploading, etc.) in a chat.

        Args:
            chat_id (int): The chat ID.
            chat_type (aiobale.enums.ChatType): The type of chat.
            typing_mode (aiobale.enums.TypingMode, optional): The type of action (not just typing). Defaults to TEXT.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Note:
            This method is used to indicate any activity (not just typing), such as sending a photo, uploading a file, etc.
            The meaning depends on the selected TypingMode.
        """
        call = Typing(peer=Peer(id=chat_id, type=chat_type), typing_type=typing_mode)
        return await self(call)

    async def stop_typing(
        self,
        chat_id: int,
        chat_type: ChatType,
        typing_mode: TypingMode = TypingMode.TEXT,
    ) -> DefaultResponse:
        """
        Notifies the server that you have stopped performing an action (typing, uploading, etc.) in a chat.

        Args:
            chat_id (int): The chat ID.
            chat_type (aiobale.enums.ChatType): The type of chat.
            typing_mode (aiobale.enums.TypingMode, optional): The type of action (not just typing). Defaults to TEXT.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Note:
            This method is used to indicate stopping any activity (not just typing), such as sending a photo, uploading a file, etc.
            The meaning depends on the selected TypingMode.
        """
        call = StopTyping(
            peer=Peer(id=chat_id, type=chat_type), typing_type=typing_mode
        )
        return await self(call)

    async def get_parameters(self) -> List[ExtKeyValue]:
        """
        Retrieves a list of key-value parameters for the current user or session.

        These parameters are typically used for privacy settings, chat drafts, and other configuration options.
        For more information about available parameters and their usage, please refer to our website.

        Args:
            None

        Returns:
            List[aiobale.types.ExtKeyValue]: A list of key-value pairs representing user/session parameters.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = GetParameters()
        result: ParametersResponse = await self(call)
        return result.params

    async def edit_parameter(self, key: str, value: str) -> DefaultResponse:
        """
        Edits or sets a specific parameter for the current user or session.

        Parameters can be used for privacy settings, chat drafts, and other customizations.
        For details on available keys and their effects, check our website.

        Args:
            key (str): The parameter key to edit.
            value (str): The new value for the parameter.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        call = EditParameter(key=key, value=value)
        return await self(call)

    async def get_messages_reactions(
        self,
        messages: List[Union[Message, InfoMessage, OtherMessage]],
        chat_id: int,
        chat_type: ChatType,
    ) -> List[MessageReactions]:
        """
        Retrieves reactions for a list of messages in a specific chat.

        Useful for displaying which users have reacted to messages and what reactions were used.

        Args:
            messages (List[Union[aiobale.types.Message, InfoMessage, OtherMessage]]): The messages to get reactions for.
            chat_id (int): The chat ID containing the messages.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            List[aiobale.types.MessageReactions]: List of reactions data for each message.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        other_messages = [self._ensure_other_message(message) for message in messages]
        peer = Peer(id=chat_id, type=chat_type)

        call = GetMessagesReactions(
            peer=peer,
            message_ids=other_messages,
            origin_peer=peer,
            origin_message_ids=other_messages,
        )
        result: ReactionsResponse = await self(call)
        return result.messages

    async def get_message_reactions(
        self,
        message: Union[Message, InfoMessage, OtherMessage],
        chat_id: int,
        chat_type: ChatType,
    ) -> Optional[MessageReactions]:
        """
        Retrieves reactions for a single message in a chat.

        Args:
            message (Union[aiobale.types.Message, InfoMessage, OtherMessage]): The message to get reactions for.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            Optional[aiobale.types.MessageReactions]: Reactions for the message, or None if not found.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        result = await self.get_messages_reactions(
            messages=[message], chat_id=chat_id, chat_type=chat_type
        )
        return result[0] if result else None

    async def get_reaction_list(
        self,
        emojy: str,
        message: Union[Message, InfoMessage, OtherMessage],
        chat_id: int,
        chat_type: ChatType,
        page: int = 1,
        limit: int = 20,
    ) -> List[ReactionData]:
        """
        Retrieves a paginated list of users who reacted to a message with a specific emoji.

        Useful for displaying which users used a particular reaction on a message.

        Args:
            emojy (str): The emoji to filter reactions by.
            message (Union[aiobale.types.Message, InfoMessage, OtherMessage]): The message to get reactions for.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.
            page (int, optional): Page number for pagination. Defaults to 1.
            limit (int, optional): Number of results per page. Defaults to 20.

        Returns:
            List[aiobale.types.ReactionData]: List of users and their reaction details.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer = Peer(id=chat_id, type=chat_type)
        call = GetMessageReactionsList(
            peer=peer,
            message_id=message.message_id,
            date=message.date,
            emojy=emojy,
            page=page,
            limit=limit,
        )
        result: ReactionListResponse = await self(call)
        return result.data

    async def set_reaction(
        self,
        emojy: str,
        message: Union[Message, InfoMessage, OtherMessage],
        chat_id: int,
        chat_type: ChatType,
    ) -> List[Reaction]:
        """
        Sets a reaction (emoji) on a specific message in a chat.

        Args:
            emojy (str): The emoji to react with.
            message (Union[aiobale.types.Message, InfoMessage, OtherMessage]): The message to react to.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            List[aiobale.types.Reaction]: List of reactions after the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer = Peer(id=chat_id, type=chat_type)
        call = MessageSetReaction(
            peer=peer, message_id=message.message_id, date=message.date, emojy=emojy
        )
        result: ReactionSentResponse = await self(call)
        return result.reactions

    async def remove_reaction(
        self,
        emojy: str,
        message: Union[Message, InfoMessage, OtherMessage],
        chat_id: int,
        chat_type: ChatType,
    ) -> List[Reaction]:
        """
        Removes a specific reaction (emoji) from a message in a chat.

        Args:
            emojy (str): The emoji to remove.
            message (Union[aiobale.types.Message, InfoMessage, OtherMessage]): The message to remove the reaction from.
            chat_id (int): The chat ID containing the message.
            chat_type (aiobale.enums.ChatType): The type of chat.

        Returns:
            List[aiobale.types.Reaction]: List of reactions after removal.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer = Peer(id=chat_id, type=chat_type)
        call = MessageRemoveReaction(
            peer=peer, message_id=message.message_id, date=message.date, emojy=emojy
        )
        result: ReactionSentResponse = await self(call)
        return result.reactions

    async def get_messages_views(
        self, messages: List[Union[Message, InfoMessage, OtherMessage]], chat_id: int
    ) -> List[MessageViews]:
        """
        Retrieves view counts for a list of messages in a chat.

        Useful for analytics and tracking message engagement.

        **Note:** This method is only applicable for channels.

        Args:
            messages (List[Union[aiobale.types.Message, InfoMessage, OtherMessage]]): The messages to get views for.
            chat_id (int): The chat ID containing the messages.

        Returns:
            List[aiobale.types.MessageViews]: List of view counts for each message.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        other_messages = [self._ensure_other_message(message) for message in messages]
        peer = Peer(id=chat_id, type=2)

        call = GetMessagesViews(peer=peer, message_ids=other_messages)
        result: ViewsResponse = await self(call)
        return result.messages

    async def get_message_views(
        self, message: Union[Message, InfoMessage, OtherMessage], chat_id: int
    ) -> List[MessageViews]:
        """
        Retrieves view count for a single message in a chat.

        **Note:** This method is only applicable for channels.

        Args:
            message (Union[aiobale.types.Message, InfoMessage, OtherMessage]): The message to get views for.
            chat_id (int): The chat ID containing the message.

        Returns:
            List[aiobale.types.MessageViews]: View count for the message.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        return await self.get_messages_views(messages=[message], chat_id=chat_id)

    async def get_full_group(self, chat_id: int) -> FullGroup:
        """
        Loads detailed information about a group or channel.

        This includes group settings, member counts, permissions, and other metadata.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.FullGroup: Detailed information about the group.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer = ShortPeer(id=chat_id)
        call = GetFullGroup(group=peer)

        result: FullGroupResponse = await self(call)
        return result.fullgroup

    async def load_members(
        self,
        chat_id: int,
        limit: int = 20,
        next_offset: Optional[int] = None,
        condition: Literal["none", "excepted_permissions", "contacts"] = "none",
    ) -> List[Member]:
        """
        Loads members of a group or channel with optional filtering.

        You can filter members by contacts or by those with specific permissions.
        For more information about available conditions and their use cases, check our website.

        Args:
            chat_id (int): The group or channel ID.
            limit (int, optional): Number of members to load. Defaults to 20.
            next_offset (Optional[int], optional): Offset for pagination. Defaults to None.
            condition (Literal["none", "excepted_permissions", "contacts"], optional): Filter condition for members.

        Returns:
            List[aiobale.types.Member]: List of group/channel members.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        peer = ShortPeer(id=chat_id)

        condition_map = {
            "contacts": Condition(contacts=BoolValue(value=True)),
            "excepted_permissions": Condition(
                excepted_permissions=BoolValue(value=True)
            ),
        }
        condition_type = condition_map.get(condition)

        call = LoadMembers(
            group=peer,
            limit=limit,
            next_offset=StringValue(value=str(next_offset)),
            condition=condition_type,
        )

        result: MembersResponse = await self(call)
        return result.members

    async def create_group(
        self,
        title: str,
        username: Optional[str] = None,
        users: Tuple[int] = (),
        group_type: GroupType = GroupType.GROUP,
    ) -> GroupCreatedResponse:
        """
        Creates a new group or channel.

        You can specify a title, optional username (for public groups/channels), initial members, and the type (group or channel).
        The restriction will be set to PUBLIC if a username is provided, otherwise PRIVATE.

        Args:
            title (str): The title of the group or channel.
            username (Optional[str], optional): The public username (for public groups/channels).
            users (Tuple[int], optional): Initial user IDs to add to the group/channel.
            group_type (aiobale.enums.GroupType, optional): The type (group or channel).

        Returns:
            aiobale.types.responses.GroupCreatedResponse: The result of the group/channel creation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        random_id = generate_id()
        normalized_users = self._normalize_users_list(users) if users else []
        users = [ShortPeer(id=v) for v in normalized_users]
        restriction = Restriction.PUBLIC if username else Restriction.PRIVATE

        call = CreateGroup(
            random_id=random_id,
            title=title,
            users=users,
            username=StringValue(value=username),
            group_type=group_type,
            restriction=restriction,
        )

        return await self(call)

    async def create_channel(
        self, title: str, username: Optional[str] = None, users: Tuple[int] = ()
    ) -> GroupCreatedResponse:
        """
        Creates a new channel.

        Args:
            title (str): The title of the channel.
            username (Optional[str], optional): The public username for the channel (for public channels).
            users (Tuple[int], optional): Initial user IDs to add to the channel.

        Returns:
            aiobale.types.responses.GroupCreatedResponse: The result of the channel creation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method is used to create a channel, which is similar to a group but intended for broadcasting messages to a large audience. You can specify a title, an optional public username, and initial members. For more details about channel settings and restrictions, check our website.
        """
        return await self.create_group(
            title=title, username=username, users=users, group_type=GroupType.CHANNEL
        )

    async def invite_users(
        self,
        chat_id: Union[int, Chat, Peer, ShortPeer, List[Any], Tuple[Any, ...]],
        users: Optional[Union[int, User, Peer, ShortPeer, List[Any], Tuple[Any, ...], Set[Any]]] = None,
    ) -> InviteResponse:
        """
        Invites one or more users to a group or channel.

        Args:
            chat_id (Union[int, Chat, Peer, ShortPeer]): The target group or channel ID.
            users (Union[int, User, List[int], Tuple[int]]): User ID(s) or User object(s) to invite.

        Returns:
            aiobale.types.responses.InviteResponse: The result of the invite operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.
        """
        if users is None:
            raise ValueError("Both chat_id and users must be provided to invite_users().")

        # Flexible argument resolution: handle both (chat_id, users) and legacy (users, chat_id)
        if isinstance(chat_id, (list, tuple, set)) and (isinstance(users, int) or hasattr(users, "id")):
            target_chat_id = self._normalize_peer_id(users)
            target_users = self._normalize_users_list(chat_id)
        else:
            target_chat_id = self._normalize_peer_id(chat_id)
            target_users = self._normalize_users_list(users)

        call = InviteUsers(
            group=ShortPeer(id=target_chat_id),
            random_id=generate_id(12),
            users=[ShortPeer(id=u) for u in target_users],
        )
        return await self(call)

    async def invite_user(
        self,
        chat_id: Union[int, Chat, Peer, ShortPeer],
        user: Union[int, User, Peer, ShortPeer],
    ) -> InviteResponse:
        """
        Convenience alias to invite a single user to a group or channel.
        """
        return await self.invite_users(chat_id=chat_id, users=user)

    async def edit_group_title(self, title: str, chat_id: int) -> DefaultResponse:
        """
        Edits the title of a group or channel.

        Args:
            title (str): The new title.
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to change the title of an existing group or channel. For title length limits and formatting rules, check our website.
        """
        call = EditGroupTitle(
            group=ShortPeer(id=chat_id), random_id=generate_id(12), title=title
        )
        return await self(call)

    async def edit_group_about(self, about: str, chat_id: int) -> DefaultResponse:
        """
        Edits the "about" section of a group or channel.

        Args:
            about (str): The new about text.
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method updates the description or "about" section for a group or channel. For content guidelines and maximum length, check our website.
        """
        call = EditGroupAbout(
            group=ShortPeer(id=chat_id),
            random_id=generate_id(12),
            about=StringValue(value=about),
        )
        return await self(call)

    async def make_group_public(self, chat_id: int, username: str) -> DefaultResponse:
        """
        Makes a group or channel public by assigning a username.

        Args:
            chat_id (int): The group or channel ID.
            username (str): The public username to assign.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method sets the group or channel restriction to PUBLIC and assigns a username, making it accessible via a public link. For username rules and restrictions, check our website.
        """
        call = SetRestriction(
            group=ShortPeer(id=chat_id),
            restriction=Restriction.PUBLIC,
            username=StringValue(value=username),
        )
        return await self(call)

    async def make_group_private(self, chat_id: int) -> DefaultResponse:
        """
        Makes a group or channel private.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method sets the group or channel restriction to PRIVATE, removing any public username and link. For more details about privacy settings, check our website.
        """
        call = SetRestriction(
            group=ShortPeer(id=chat_id), restriction=Restriction.PRIVATE
        )
        return await self(call)

    async def get_group_link(self, chat_id: int) -> str:
        """
        Retrieves the invite link for a group or channel.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            str: The invite URL.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to get the current invite link for a group or channel. This link can be shared with others to join the group. For more information about link expiration and usage, check our website.
        """
        call = GetGroupInviteURL(group=ShortPeer(id=chat_id))
        result: InviteURLResponse = await self(call)
        return result.url

    async def revoke_group_link(self, chat_id: int) -> str:
        """
        Revokes the current invite link for a group or channel and generates a new one.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            str: The new invite URL.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method invalidates the existing invite link and creates a new one. Use this to reset access if the link has been shared too widely. For more details, check our website.
        """
        call = RevokeInviteURL(group=ShortPeer(id=chat_id))
        result: InviteURLResponse = await self(call)
        return result.url

    async def leave_group(self, chat_id: int) -> DefaultResponse:
        """
        Leaves a group or channel.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the leave operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to exit a group or channel. You will no longer receive messages from it. For more information about leaving and rejoining, check our website.
        """
        call = LeaveGroup(group=ShortPeer(id=chat_id), random_id=generate_id(12))
        return await self(call)

    async def transfer_group_ownership(
        self, chat_id: int, new_owner: int
    ) -> DefaultResponse:
        """
        Transfers ownership of a group or channel to another user.

        Args:
            chat_id (int): The group or channel ID.
            new_owner (int): The user ID of the new owner.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the transfer operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method allows the current owner to assign ownership to another user. Only the owner can perform this action. For more details about ownership transfer, check our website.
        """
        call = TransferOwnership(group=ShortPeer(id=chat_id), new_owner=new_owner)
        return await self(call)

    async def make_user_admin(
        self, chat_id: int, user_id: int, admin_name: Optional[str] = None
    ) -> DefaultResponse:
        """
        Assigns admin privileges to a user in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            user_id (int): The user ID to make admin.
            admin_name (Optional[str], optional): Custom admin name (optional).

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to promote a user to admin status. You can optionally assign a custom admin name.
        Note: To assign specific admin rights and permissions, you must use the `set_member_permissions` method after creating the admin.
        For more information about admin roles and permissions, check our website.
        """
        call = MakeUserAdmin(
            group=ShortPeer(id=chat_id),
            user=ShortPeer(id=user_id),
            admin_name=StringValue(value=admin_name),
        )
        return await self(call)

    async def remove_admin(self, chat_id: int, user_id: int) -> DefaultResponse:
        """
        Removes admin privileges from a user in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            user_id (int): The user ID to remove as admin.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method demotes an admin to a regular member. For more information about admin management, check our website.
        """
        call = RemoveUserAdmin(group=ShortPeer(id=chat_id), user=ShortPeer(id=user_id))
        return await self(call)

    async def kick_user(self, chat_id: int, user_id: int) -> DefaultResponse:
        """
        Removes a user from a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            user_id (int): The user ID to remove.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the kick operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to forcibly remove a user from a group or channel. For more details about kicking users and restrictions, check our website.
        """
        call = KickUser(
            group=ShortPeer(id=chat_id),
            user=ShortPeer(id=user_id),
            random_id=generate_id(12),
        )
        return await self(call)

    async def join_chat(self, token_or_url: str) -> JoinedGroupResponse:
        """
        Joins a group or channel using an invite token or URL.

        Args:
            token_or_url (str): The invite token or URL.

        Returns:
            aiobale.types.responses.JoinedGroupResponse: The result of the join operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to join a group or channel via an invite link. The token is extracted automatically from the URL if needed. For more information about joining groups, check our website.
        """
        token = extract_join_token(token_or_url)
        call = JoinGroup(token=token)
        return await self(call)

    async def join_public_chat(self, chat_id: int) -> JoinedGroupResponse:
        """
        Joins a public group or channel by its ID.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.JoinedGroupResponse: The result of the join operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method allows you to join a public group or channel directly by its ID. For more details about public chats, check our website.
        """
        call = JoinPublicGroup(peer=Peer(id=chat_id, type=ChatType.GROUP))
        return await self(call)

    async def pin_group_message(
        self,
        message: Union[Message, MessageData, InfoMessage, OtherMessage],
        chat_id: int,
    ) -> DefaultResponse:
        """
        Pins a message in a group or channel.

        Args:
            message (Union[aiobale.types.Message, MessageData, InfoMessage, OtherMessage]): The message to pin.
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the pin operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to highlight important messages by pinning them in a group or channel. For more information about pin limits and visibility, check our website.
        """
        call = PinGroupMessage(
            group=ShortPeer(id=chat_id),
            message_id=message.message_id,
            date=message.date,
        )
        return await self(call)

    async def unpin_group_message(
        self,
        message: Union[Message, MessageData, InfoMessage, OtherMessage],
        chat_id: int,
    ) -> DefaultResponse:
        """
        Unpins a specific message in a group or channel.

        Args:
            message (Union[aiobale.types.Message, MessageData, InfoMessage, OtherMessage]): The message to unpin.
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the unpin operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method removes a pinned message from the group or channel. For more details about pin management, check our website.
        """
        call = RemoveSinglePin(
            group=ShortPeer(id=chat_id),
            message_id=message.message_id,
            date=message.date,
        )
        return await self(call)

    async def remove_group_pins(self, chat_id: int) -> DefaultResponse:
        """
        Removes all pinned messages from a group or channel.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to clear all pinned messages at once. For more information about pin limits and management, check our website.
        """
        call = RemoveAllPins(group=ShortPeer(id=chat_id))
        return await self(call)

    async def get_group_pins(
        self, chat_id: int, page: int = 1, limit: int = 20
    ) -> GetPinsResponse:
        """
        Retrieves a paginated list of pinned messages in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            page (int, optional): Page number for pagination. Defaults to 1.
            limit (int, optional): Number of results per page. Defaults to 20.

        Returns:
            aiobale.types.responses.GetPinsResponse: The response containing pinned messages.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to view all pinned messages, with support for pagination. For more details about pin history and limits, check our website.
        """
        call = GetPins(group=ShortPeer(id=chat_id), page=page, limit=limit)
        return await self(call)

    async def edit_chat_username(self, chat_id: int, username: str) -> DefaultResponse:
        """
        Edits the public username of a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            username (str): The new public username.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the edit operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method changes the public username, which affects the group's or channel's public link. For username rules and restrictions, check our website.
        """
        call = EditChannelUsername(
            group=ShortPeer(id=chat_id), username=username, random_id=generate_id(12)
        )
        return await self(call)

    async def get_member_permissions(self, chat_id: int, user_id: int) -> Permissions:
        """
        Retrieves the permissions for a specific member in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            user_id (int): The user ID of the member.

        Returns:
            aiobale.types.Permissions: The permissions object for the member.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to view what actions a member can perform in a group or channel. For more details about permission types, check our website.
        """
        call = GetMemberPermissions(
            group=ShortPeer(id=chat_id), user=ShortPeer(id=user_id)
        )
        result: MemberPermissionsResponse = await self(call)
        return result.permissions

    async def set_member_permissions(
        self, chat_id: int, user_id: int, permissions: Permissions
    ) -> DefaultResponse:
        """
        Sets custom permissions for a member in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            user_id (int): The user ID of the member.
            permissions (aiobale.types.Permissions): The permissions to assign.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method allows you to customize what a member can do, such as sending messages or managing pins.
        Note: This is the only way to assign specific rights to admins in a group or channel. After creating a new admin, use this method to set their permissions and rights. For more information about permission settings, check our website.
        """
        call = SetMemberPermissions(
            group=ShortPeer(id=chat_id),
            user=ShortPeer(id=user_id),
            permissions=permissions,
        )
        return await self(call)

    async def set_group_permissions(
        self, chat_id: int, permissions: Permissions
    ) -> DefaultResponse:
        """
        Sets default permissions for all members in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            permissions (aiobale.types.Permissions): The default permissions to assign.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to set the baseline permissions for all members. Individual permissions can still be customized. For more details, check our website.
        """
        call = SetGroupDefaultPermissions(
            group=ShortPeer(id=chat_id),
            permissions=permissions,
        )
        return await self(call)

    async def get_banned_users(self, chat_id: int) -> List[BanData]:
        """
        Retrieves a list of banned users in a group or channel.

        Args:
            chat_id (int): The group or channel ID.

        Returns:
            List[aiobale.types.BanData]: List of banned users and their ban details.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to view users who have been banned, including ban reasons and durations. For more details about banning policies, check our website.
        """
        call = GetBannedUsers(group=ShortPeer(id=chat_id))
        result: BannedUsersResponse = await self(call)
        return result.users

    async def unban_user(self, chat_id: int, user_id: int) -> DefaultResponse:
        """
        Unbans a user in a group or channel.

        Args:
            chat_id (int): The group or channel ID.
            user_id (int): The user ID to unban.

        Returns:
            aiobale.types.responses.DefaultResponse: The result of the unban operation.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method restores access for a previously banned user. For more information about ban management, check our website.
        """
        call = UnbanUser(group=ShortPeer(id=chat_id), user=ShortPeer(id=user_id))
        return await self(call)

    async def get_group_preview(self, token_or_url: str) -> FullGroup:
        """
        Retrieves a preview of a group or channel using an invite token or URL.

        Args:
            token_or_url (str): The invite token or URL.

        Returns:
            aiobale.types.FullGroup: Detailed information about the group or channel.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to view group/channel details before joining, such as title and member count. For more information about previews, check our website.
        """
        token = extract_join_token(token_or_url)
        call = GetGroupPreview(token=token)
        result: FullGroupResponse = await self(call)
        return result.fullgroup

    async def get_file(self, file_id: int, access_hash: int) -> Optional[FileURL]:
        """
        Retrieves a direct file URL for downloading media stored on Bale servers.

        Args:
            file_id (int): Unique identifier of the file.
            access_hash (int): Access hash associated with the file, used for validation.

        Returns:
            Optional[aiobale.types.FileURL]: File URL and metadata, or None if not found.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Use this method to retrieve download links for existing media such as photos, videos, or documents.
        """
        call = GetFileUrl(file=FileInfo(file_id=file_id, access_hash=access_hash))
        result: FileURLResponse = await self(call)
        return result.file_urls[0] if result.file_urls else None

    async def download_file(
        self,
        file_id: int,
        access_hash: int,
        destination: Optional[Union[BinaryIO, pathlib.Path, str]] = None,
        seek: bool = True,
    ) -> Optional[BinaryIO]:
        """
        Downloads a file from Bale servers using its file ID and access hash.

        Args:
            file_id (int): Unique identifier of the file.
            access_hash (int): Access hash for the file.
            destination (Optional[Union[BinaryIO, pathlib.Path, str]]): File-like object or file path to save the file to.
                - If None, returns the file content in a `BytesIO` object.
            seek (bool): Whether to seek the returned BinaryIO to the beginning. Default is True.

        Returns:
            Optional[BinaryIO]: The file content in a BinaryIO object if destination was None or BinaryIO. Otherwise, None.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        This method is suitable for downloading files directly into memory or saving them to disk. Make sure to use `seek=False`
        if you want to avoid rewinding the stream.
        """
        file_info = await self.get_file(file_id, access_hash)

        if destination is None:
            destination = io.BytesIO()

        stream = self.session.stream_content(
            url=file_info.url,
            chunk_size=file_info.chunk_size,
            raise_for_status=True,
        )

        try:
            if isinstance(destination, (str, pathlib.Path)):
                await self.__download_file(destination=destination, stream=stream)
                return None
            return await self.__download_file_binary_io(
                destination=destination, seek=seek, stream=stream
            )
        finally:
            await stream.aclose()

    def _build_chat(
        self, chat_id: Optional[int], chat_type: Optional[ChatType]
    ) -> Optional[Chat]:
        if chat_id is None or chat_type is None:
            return None
        return Chat(id=chat_id, type=chat_type)

    async def get_file_upload_url(
        self,
        size: int,
        name: str,
        mime_type: str,
        chat: Optional[Chat] = None,
        send_type: Optional[SendType] = None,
    ) -> FileUploadInfo:
        """
        Requests an upload URL from Bale's server for uploading a file.

        Args:
            size (int): Size of the file in bytes.
            name (str): File name including extension.
            mime_type (str): MIME type of the file (e.g., 'image/jpeg', 'video/mp4').
            chat (Optional[Chat]): Target chat to associate the upload with.
            send_type (Optional[SendType]): Optional hint about the file's intended use (e.g., voice, gif).

        Returns:
            aiobale.types.FileUploadInfo: Contains upload URL, chunk size, and file ID.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Note:
            You may omit `chat` and `send_type` when the upload is not directly tied to a specific message or chat —
            for example, when uploading a profile picture or avatar.
        """
        call = GetFileUploadUrl(
            expected_size=size,
            user_id=self.id,
            name=name,
            mime_type=mime_type,
            chat=chat,
            send_type=SendTypeModel(type=send_type),
        )
        return await self(call)

    async def upload_file(
        self,
        file: FileInput,
        chat_id: Optional[int] = None,
        chat_type: Optional[ChatType] = None,
        send_type: Optional[SendType] = None,
        progress_callback: Optional[Callable[[int, Optional[int]], None]] = None,
    ) -> FileDetails:
        """
        Uploads a file to Bale servers and returns its metadata.

        Args:
            file (FileInput): A `FileInput` object representing the file to be uploaded.
            chat_id (Optional[int]): ID of the target chat (optional).
            chat_type (Optional[ChatType]): Type of the target chat (e.g., user, group).
            send_type (Optional[SendType]): Optional hint for how the file will be used (e.g., voice, gif).
            progress_callback (Optional[Callable[[int, Optional[int]], None]]): Callback for upload progress,
                called with bytes sent and total size.

        Returns:
            aiobale.types.FileDetails: Information about the uploaded file including file ID, name, size, and MIME type.

        Raises:
            BaleError: If the server returns an error.
            AiobaleError: For client-side errors.

        Note:
            `chat_id`, `chat_type`, and `send_type` can be omitted when uploading files for non-message-related purposes,
            such as updating a user or group profile photo.
        """
        file_info = file.info
        chat = self._build_chat(chat_id, chat_type)

        upload_info = await self.get_file_upload_url(
            size=file_info.size,
            name=file_info.name,
            mime_type=file_info.mime_type,
            chat=chat,
            send_type=send_type,
        )

        await self.session.upload(
            file=file,
            url=upload_info.url,
            token=self.__token,
            chunk_size=upload_info.chunk_size,
            progress_callback=progress_callback,
        )

        return FileDetails(
            name=file_info.name,
            size=file_info.size,
            mime_type=file_info.mime_type,
            file_id=upload_info.file_id,
            access_hash=self.id,
        )

    async def _send_file_message(
        self,
        file: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        message_id: Optional[int] = None,
        send_type: SendType = SendType.DOCUMENT,
        thumb: Optional[Thumbnail] = None,
        ext: Optional[DocumentsExt] = None,
        use_own_content: bool = False,
    ) -> Message:
        if isinstance(file, (str, pathlib.Path, bytes, io.IOBase)):
            file = FileInput(file)

        if isinstance(file, FileInput):
            file_info = await self.upload_file(
                file=file, chat_id=chat_id, chat_type=chat_type, send_type=send_type
            )
        else:
            file_info = file

        chat = self._build_chat(chat_id, chat_type)
        peer = self._resolve_peer(chat)

        message_id = message_id or generate_id()
        self._ignored_messages.targets.append(message_id)

        if isinstance(file_info, DocumentMessage) and use_own_content:
            document = file_info
        else:
            if caption is not None:
                caption = MessageCaption(content=caption)

            document = DocumentMessage(
                file_id=file_info.file_id,
                size=file_info.size,
                name=file_info.name,
                mime_type=file_info.mime_type,
                access_hash=file_info.access_hash,
                caption=caption,
                thumb=thumb,
                ext=ext,
            )

        content = MessageContent(document=document)

        if reply_markup:
            markup_obj = self._build_inline_keyboard(reply_markup)
            content = MessageContent(
                bot_message=TemplateMessage(
                    message=content, inline_keyboard_markup=markup_obj
                )
            )

        if reply_to is not None:
            reply_to = self._ensure_info_message(reply_to)

        call = SendMessage(
            peer=peer,
            message_id=message_id,
            content=content,
            chat=chat,
            reply_to=reply_to,
        )

        result: MessageResponse = await self(call)
        return result.message

    async def send_document(
        self,
        file: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        message_id: Optional[int] = None,
        use_own_content: bool = False,
    ) -> Message:
        """
        Sends a document file to the specified chat.

        Args:
            file (Union[FileDetails, DocumentMessage, FileInput]): File or message representing the document.
            chat_id (int): ID of the target chat.
            chat_type (ChatType): Type of the chat (user, group, etc.).
            caption (Optional[str]): Text to accompany the document.
            reply_to (Optional[Union[Message, InfoMessage]]): Optional message to reply to.
            message_id (Optional[int]): Optional custom message ID.
            use_own_content (bool, optional): Whether to send the file using the provided content instead of only using file ID and access hash. Defaults to False.

        Returns:
            aiobale.types.Message: The message containing the sent document.

        Note:
            No additional metadata is required, but sending descriptive captions helps users identify the file.
        """
        return await self._send_file_message(
            file=file,
            chat_id=chat_id,
            chat_type=chat_type,
            caption=caption,
            reply_to=reply_to,
            message_id=message_id,
            send_type=SendType.DOCUMENT,
            reply_markup=reply_markup,
            use_own_content=use_own_content,
        )

    async def _get_thumb(
        self, cover_thumb: FileInput, cover_width: int, cover_height: int
    ) -> Thumbnail:
        if cover_thumb.info.size > 2 * 1024:
            raise AiobaleError("Cover should not be larger than 2KB")

        thumb_width = 50
        thumb_height = int((thumb_width / cover_width) * cover_height)
        return Thumbnail(
            w=thumb_width, h=thumb_height, image=await cover_thumb.get_content()
        )

    async def send_photo(
        self,
        photo: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        cover_thumb: Optional[FileInput] = None,
        cover_width: int = 1000,
        cover_height: int = 1000,
        message_id: Optional[int] = None,
    ) -> Message:
        """
        Sends a photo to the specified chat.

        Args:
            photo (Union[FileDetails, DocumentMessage, FileInput]): The image file to send.
            chat_id (int): ID of the target chat.
            chat_type (ChatType): Type of the chat.
            caption (Optional[str]): Caption to accompany the photo.
            reply_to (Optional[Union[Message, InfoMessage]]): Optional message to reply to.
            cover_thumb (Optional[FileInput]): Small preview thumbnail (≤ 2 KB).
            cover_width (int): Width of the photo in pixels. Default is 1000.
            cover_height (int): Height of the photo in pixels. Default is 1000.
            message_id (Optional[int]): Optional custom message ID.

        Returns:
            aiobale.types.Message: The message containing the sent photo.

        Note:
            Providing `cover_thumb`, `cover_width`, and `cover_height` is optional but enhances preview display in Bale apps.
            The `cover_thumb` must be no larger than 2 KB.
        """
        if cover_thumb is not None:
            cover_thumb = await self._get_thumb(
                cover_thumb=cover_thumb,
                cover_width=cover_width,
                cover_height=cover_height,
            )

        ext = DocumentsExt(photo=PhotoExt(w=cover_width, h=cover_height))
        return await self._send_file_message(
            file=photo,
            chat_id=chat_id,
            chat_type=chat_type,
            caption=caption,
            reply_to=reply_to,
            reply_markup=reply_markup,
            message_id=message_id,
            send_type=SendType.PHOTO,
            thumb=cover_thumb,
            ext=ext,
        )

    async def send_video(
        self,
        video: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        cover_thumb: Optional[FileInput] = None,
        cover_width: int = 1000,
        cover_height: int = 1000,
        duration: Optional[int] = None,
        message_id: Optional[int] = None,
    ) -> Message:
        """
        Sends a video file to the specified chat.

        Args:
            video (Union[FileDetails, DocumentMessage, FileInput]): The video file to send.
            chat_id (int): ID of the target chat.
            chat_type (ChatType): Type of the chat.
            caption (Optional[str]): Caption for the video.
            reply_to (Optional[Union[Message, InfoMessage]]): Optional message to reply to.
            cover_thumb (Optional[FileInput]): Preview thumbnail (≤ 2 KB).
            cover_width (int): Width of the video in pixels. Default is 1000.
            cover_height (int): Height of the video in pixels. Default is 1000.
            duration (Optional[int]): Duration of the video in milliseconds.
            message_id (Optional[int]): Optional custom message ID.

        Returns:
            aiobale.types.Message: The message containing the sent video.

        Note:
            Providing `duration`, `cover_thumb`, and dimensions enhances the video preview before loading.
            `cover_thumb` must be at most 2 KB in size.
        """
        if cover_thumb is not None:
            cover_thumb = await self._get_thumb(
                cover_thumb=cover_thumb,
                cover_width=cover_width,
                cover_height=cover_height,
            )

        ext = DocumentsExt(
            video=VideoExt(w=cover_width, h=cover_height, duration=duration)
        )
        return await self._send_file_message(
            file=video,
            chat_id=chat_id,
            chat_type=chat_type,
            caption=caption,
            reply_to=reply_to,
            reply_markup=reply_markup,
            message_id=message_id,
            send_type=SendType.VIDEO,
            thumb=cover_thumb,
            ext=ext,
        )

    async def send_voice(
        self,
        voice: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        duration: Optional[int] = None,
        message_id: Optional[int] = None,
    ) -> Message:
        """
        Sends a voice message to the specified chat.

        Args:
            voice (Union[FileDetails, DocumentMessage, FileInput]): The voice file to send.
            chat_id (int): ID of the target chat.
            chat_type (ChatType): Type of the chat.
            caption (Optional[str]): Optional caption.
            reply_to (Optional[Union[Message, InfoMessage]]): Optional message to reply to.
            duration (Optional[int]): Duration of the voice message in milliseconds.
            message_id (Optional[int]): Optional custom message ID.

        Returns:
            aiobale.types.Message: The message containing the sent voice.

        Note:
            Supplying the `duration` is optional, but improves the waveform preview in Bale apps before playback.
        """
        ext = DocumentsExt(voice=VoiceExt(duration=duration))
        return await self._send_file_message(
            file=voice,
            chat_id=chat_id,
            chat_type=chat_type,
            caption=caption,
            reply_to=reply_to,
            reply_markup=reply_markup,
            message_id=message_id,
            send_type=SendType.VOICE,
            ext=ext,
        )

    async def send_audio(
        self,
        audio: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        duration: Optional[int] = None,
        album: Optional[str] = None,
        genre: Optional[str] = None,
        track: Optional[str] = None,
        message_id: Optional[int] = None,
    ) -> Message:
        """
        Sends a music/audio file to the specified chat.

        Args:
            audio (Union[FileDetails, DocumentMessage, FileInput]): The audio file to send.
            chat_id (int): ID of the target chat.
            chat_type (ChatType): Type of the chat.
            caption (Optional[str]): Caption to accompany the audio.
            reply_to (Optional[Union[Message, InfoMessage]]): Optional message to reply to.
            duration (Optional[int]): Duration of the audio in milliseconds.
            album (Optional[str]): Album title.
            genre (Optional[str]): Music genre.
            track (Optional[str]): Track name or number.
            message_id (Optional[int]): Optional custom message ID.

        Returns:
            aiobale.types.Message: The message containing the sent audio.

        Note:
            Metadata such as `duration`, `album`, `genre`, and `track` are optional but improve the preview shown before loading the audio.
        """
        ext = DocumentsExt(
            audio=AudioExt(album=album, genre=genre, track=track, duration=duration)
        )
        return await self._send_file_message(
            file=audio,
            chat_id=chat_id,
            chat_type=chat_type,
            caption=caption,
            reply_to=reply_to,
            reply_markup=reply_markup,
            message_id=message_id,
            send_type=SendType.AUDIO,
            ext=ext,
        )

    async def send_gif(
        self,
        gif: Union[FileDetails, DocumentMessage, FileInput, str, pathlib.Path, bytes, io.IOBase],
        chat_id: int,
        chat_type: ChatType,
        caption: Optional[str] = None,
        reply_to: Optional[Union[Message, InfoMessage]] = None,
        reply_markup: Optional[InlineKeyboardMarkup] = None,
        cover_thumb: Optional[FileInput] = None,
        cover_width: int = 1000,
        cover_height: int = 1000,
        duration: Optional[int] = None,
        message_id: Optional[int] = None,
    ) -> Message:
        """
        Sends an animated GIF to the specified chat.

        Args:
            gif (Union[FileDetails, DocumentMessage, FileInput]): The GIF file to send.
            chat_id (int): ID of the target chat.
            chat_type (ChatType): Type of the chat.
            caption (Optional[str]): Caption to accompany the GIF.
            reply_to (Optional[Union[Message, InfoMessage]]): Optional message to reply to.
            cover_thumb (Optional[FileInput]): Preview thumbnail (≤ 2 KB).
            cover_width (int): Width of the GIF in pixels. Default is 1000.
            cover_height (int): Height of the GIF in pixels. Default is 1000.
            duration (Optional[int]): Duration of the GIF in milliseconds.
            message_id (Optional[int]): Optional custom message ID.

        Returns:
            aiobale.types.Message: The message containing the sent GIF.

        Note:
            Supplying `duration`, dimensions, and `cover_thumb` improves the media preview. The thumbnail must not exceed 2 KB.
        """
        if cover_thumb is not None:
            cover_thumb = await self._get_thumb(
                cover_thumb=cover_thumb,
                cover_width=cover_width,
                cover_height=cover_height,
            )

        ext = DocumentsExt(
            gif=VideoExt(w=cover_width, h=cover_height, duration=duration)
        )
        return await self._send_file_message(
            file=gif,
            chat_id=chat_id,
            chat_type=chat_type,
            caption=caption,
            reply_to=reply_to,
            reply_markup=reply_markup,
            message_id=message_id,
            send_type=SendType.GIF,
            thumb=cover_thumb,
            ext=ext,
        )

    async def get_wallet(self) -> WalletResponse:
        """
        Retrieves the current user's wallet information.

        This includes the wallet's balance, token, account data, and merchant status.

        Returns:
            WalletResponse: The response containing the wallet object and its metadata.
        """
        call = GetMyKifpools()
        return await self(call)

    async def send_gift(
        self,
        chat_id: int,
        chat_type: ChatType,
        amount: int,
        message: str,
        gift_count: int = 1,
        giving_type: GivingType = GivingType.SAME,
        show_amounts: bool = True,
        token: Optional[str] = None,
    ) -> DefaultResponse:
        """
        Sends a gift to a specified chat using the sender's wallet.

        Args:
            chat_id (int): ID of the target chat (user, group, or channel).
            chat_type (ChatType): Type of the target chat.
            amount (int): Total amount of the gift to be distributed.
            message (str): Message to accompany the gift.
            gift_count (int): Number of recipients who can claim the gift. Default is 1.
            giving_type (GivingType): Distribution type (e.g., equally or randomly). Default is SAME.
            show_amounts (bool): Whether to show individual received amounts to recipients.
            token (Optional[str]): Wallet token to authorize the gift. If not provided, it is retrieved automatically.

        Returns:
            DefaultResponse: A response indicating success or failure of the operation.

        Note:
            This method replaces the deprecated `send_giftpacket()`.
            The wallet token is required to send the gift. If not supplied, it is fetched via `get_wallet()`.
        """
        chat = Chat(id=chat_id, type=chat_type)
        peer = self._resolve_peer(chat)

        if not token:
            wallet_data = await self.get_wallet()
            token = wallet_data.wallet.token

        gift = GiftPacket(
            count=gift_count,
            total_amount=amount,
            giving_type=giving_type,
            message=StringValue(value=message),
            owner_id=self.id,
            show_amounts=BoolValue(value=show_amounts),
        )

        call = SendGiftPacketWithWallet(
            peer=peer, random_id=generate_id(), gift=gift, token=token
        )
        return await self(call)

    async def open_gift(
        self, message: Union[Message, InfoMessage], receiver_token: Optional[str] = None
    ) -> PacketResponse:
        """
        Opens a gift from a specific message using the receiver's token.

        Args:
            message (Union[Message, InfoMessage]): The message that contains the gift.
            receiver_token (Optional[str]): Token to identify the receiver. If not provided, it is fetched automatically.

        Returns:
            PacketResponse: Contains details about the opening result, such as amount received, winners, and stats.

        Note:
            This method replaces the deprecated `open_packet()`.
            If `receiver_token` is not provided, the method will call `get_wallet()` to obtain the current user's token.
        """
        message = self._ensure_info_message(message, rewrite_date=True)
        if not receiver_token:
            wallet_data = await self.get_wallet()
            receiver_token = wallet_data.wallet.token

        call = OpenGiftPacket(message=message, receiver_token=receiver_token)
        return await self(call)

    async def upvote_post(
        self, message: Union[Message, InfoMessage], album_id: Optional[int] = None
    ) -> Upvote:
        """
        Adds an upvote (like) to a given post.

        Args:
            message (Union[Message, InfoMessage]): The target message to upvote.
            album_id (Optional[int]): The album ID related to the post, if applicable.
                If None, the upvote will apply to the main message.

        Returns:
            Upvote: Object containing the updated upvote status and counts.

        Note:
            This method ensures the message is an `InfoMessage` before processing.
        """
        message = self._ensure_info_message(message, rewrite_date=True)
        call = UpvotePost(
            message=message, album_id=IntValue(value=album_id) if album_id else None
        )

        result: UpvoteResponse = await self(call)
        return result.upvote

    async def revoke_upvote(
        self, message: Union[Message, InfoMessage], album_id: Optional[int] = None
    ) -> Upvote:
        """
        Removes an existing upvote (like) from a given post.

        Args:
            message (Union[Message, InfoMessage]): The target message to remove the upvote from.
            album_id (Optional[int]): The album ID related to the post, if applicable.
                If None, the removal applies to the main message.

        Returns:
            Upvote: Object containing the updated upvote status and counts.

        Note:
            This method ensures the message is an `InfoMessage` before processing.
        """
        message = self._ensure_info_message(message, rewrite_date=True)
        call = RevokeUpvotedPost(
            message=message, album_id=IntValue(value=album_id) if album_id else None
        )

        result: UpvoteResponse = await self(call)
        return result.upvote

    async def get_upvoters(
        self,
        message: Union[Message, InfoMessage],
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> UpvotersResponse:
        """
        Retrieves the list of users who upvoted a given message.

        Args:
            message (Union[Message, InfoMessage]): The message to fetch upvoters for.
            offset (Optional[int]): The number of upvoters to skip (for pagination).
            limit (Optional[int]): The maximum number of upvoters to retrieve (for pagination).

        Returns:
            UpvotersResponse: Contains the list of upvoters and related metadata.

        Note:
            If both `offset` and `limit` are provided, they are passed as a JSON string to the API
            to support pagination.
            This method ensures the message is an `InfoMessage` before processing.
        """
        state = None
        if offset and limit:
            state = StringValue(value=json.dumps({"offset": offset, "limit": limit}))

        message = self._ensure_info_message(message, rewrite_date=True)
        call = GetMessageUpvoters(message=message, load_more_state=state)

        return await self(call)

    # --------------------------------------------------------------------------
    # Stories API Methods
    # --------------------------------------------------------------------------

    async def send_story(
        self,
        text: Optional[str] = None,
        photo: Optional[Union[str, bytes, pathlib.Path, BinaryIO]] = None,
        video: Optional[Union[str, bytes, pathlib.Path, BinaryIO]] = None,
        bg_color: str = "#09b188",
        text_color: str = "#ffffff",
        font: str = "Default",
        tag_ids: Optional[List[int]] = None,
    ) -> str:
        """
        Publishes a new story for the current user.

        Args:
            text: Text content for a text story.
            photo: Photo file (path, bytes, or file-like object) for an image story.
            video: Video file for a video story.
            bg_color: Background hex color or gradient string (default: '#09b188').
            text_color: Text hex color string (default: '#ffffff').
            font: Font name (default: 'Default').
            tag_ids: Optional list of story tag IDs.

        Returns:
            str: The created story ID.
        """
        text_story = None
        media_story = None

        if text is not None and not photo and not video:
            text_story = TextStory(
                text=text,
                config=TextStoryConfig(
                    text_font=font,
                    background_color=bg_color,
                    text_color=text_color,
                ),
            )
        elif photo or video:
            # Upload media file first
            target = photo or video
            is_video = video is not None
            uploaded = await self.upload_file(target)
            media_story = MediaStory(
                file_location={
                    "fileId": str(uploaded.file_id),
                    "accessHash": str(uploaded.access_hash),
                    "fileStorageVersion": 1,
                },
                file_size=str(uploaded.file_size or 0),
            )

        call = AddStory(
            media_story=media_story,
            text_story=text_story,
            tag_ids=tag_ids or [],
        )
        res: StoryIdResponse = await self(call)
        return res.story_id

    async def send_channel_story(
        self,
        channel_id: int,
        text: Optional[str] = None,
        photo: Optional[Union[str, bytes, pathlib.Path, BinaryIO]] = None,
        video: Optional[Union[str, bytes, pathlib.Path, BinaryIO]] = None,
        bg_color: str = "#09b188",
        text_color: str = "#ffffff",
        font: str = "Default",
        has_reply: bool = False,
        tag_ids: Optional[List[int]] = None,
    ) -> str:
        """
        Publishes a new story for a channel.

        Args:
            channel_id: The ID of the channel.
            text: Text content for a text story.
            photo: Photo file for an image story.
            video: Video file for a video story.
            bg_color: Background color.
            text_color: Text color.
            font: Font name.
            has_reply: Whether reply is enabled.
            tag_ids: Optional tag IDs.

        Returns:
            str: The created story ID.
        """
        peer = Peer(id=channel_id, type=ChatType.CHANNEL)
        text_story = None
        media_story = None

        if text is not None and not photo and not video:
            text_story = TextStory(
                text=text,
                config=TextStoryConfig(
                    text_font=font,
                    background_color=bg_color,
                    text_color=text_color,
                ),
            )
        elif photo or video:
            target = photo or video
            uploaded = await self.upload_file(target)
            media_story = MediaStory(
                file_location={
                    "fileId": str(uploaded.file_id),
                    "accessHash": str(uploaded.access_hash),
                    "fileStorageVersion": 1,
                },
                file_size=str(uploaded.file_size or 0),
            )

        call = AddChannelStory(
            peer=peer,
            media_story=media_story,
            text_story=text_story,
            has_reply=has_reply,
            tag_ids=tag_ids or [],
        )
        res: StoryIdResponse = await self(call)
        return res.story_id

    async def react_story(
        self,
        story_id: str,
        reaction: str = "❤",
        reaction_type: int = 0,
    ) -> DefaultResponse:
        """
        Leaves an emoji reaction or like on a story.

        Args:
            story_id: Unique ID of the story.
            reaction: Emoji string (default: '❤').
            reaction_type: Reaction type identifier (default: 0).
        """
        call = ReactToStory(
            story_id=story_id,
            reaction=reaction,
            reaction_type=reaction_type,
        )
        return await self(call)

    async def delete_story(self, story_id: str) -> DefaultResponse:
        """
        Deletes a published story.

        Args:
            story_id: ID of the story to remove.
        """
        call = RemoveStory(story_id=story_id)
        return await self(call)

    async def get_stories(self, get_unmutual: Optional[bool] = None) -> List[StoryItem]:
        """
        Retrieves active stories from your contacts.

        Returns:
            List[StoryItem]: List of active stories.
        """
        call = GetStories(get_unmutual=get_unmutual)
        res: StoriesResponse = await self(call)
        return res.stories

    async def get_all_stories(self, optimization: int = 0) -> AllStoriesResponse:
        """
        Fetches all available stories across contacts, channels, and popular stories.
        """
        call = GetAllStories(optimization=optimization)
        return await self(call)

    async def get_story(self, story_id: str) -> StoryDetailsResponse:
        """
        Retrieves full details of a specific story by its ID.
        """
        call = GetStoryById(story_id=story_id)
        return await self(call)

    async def get_story_viewers(self, story_id: str) -> StoryViewersResponse:
        """
        Retrieves the viewers list and metrics for a story.
        """
        call = GetViewers(story_id=story_id)
        return await self(call)

    async def reply_to_story(
        self,
        chat_id: int,
        story_id: str,
        text: str,
        owner_user_id: Optional[int] = None,
    ) -> Message:
        """
        Sends a private message replying directly to a story.

        Args:
            chat_id: The recipient chat / user ID.
            story_id: ID of the story being replied to.
            text: Text message content.
            owner_user_id: User ID of the story owner (defaults to chat_id).

        Returns:
            Message: The sent message.
        """
        owner_id = owner_user_id or chat_id
        owner_peer = Peer(id=owner_id, type=ChatType.PRIVATE)
        quoted = QuotedMessage(
            story=QuotedStory(story_id=story_id, owner=owner_peer),
        )
        return await self.send_message(
            chat_id=chat_id,
            text=text,
            chat_type=ChatType.PRIVATE,
            quoted_message=quoted,
        )

    async def load_folders(
        self,
        include_muted_unread_peers: Optional[bool] = None,
        is_new_user: Optional[bool] = None,
    ) -> DefaultResponse:
        """Loads the user's chat folders."""
        return await self(
            LoadFolders(
                include_muted_unread_peers=include_muted_unread_peers,
                is_new_user=is_new_user,
            )
        )

    async def create_folder(self, name: str, peers: Optional[List[Any]] = None) -> DefaultResponse:
        """Creates a new chat folder."""
        return await self(CreateFolder(name=name, peers=peers))

    async def create_topic(
        self,
        ex_peer: Any,
        title: str,
        emoji: Optional[str] = None,
        rid: Optional[int] = None,
    ) -> DefaultResponse:
        """Creates a topic in a topic-enabled group."""
        return await self(
            CreateTopic(
                ex_peer=ex_peer,
                title=title,
                rid=rid or generate_id(),
                emoji=emoji,
            )
        )

    async def get_topics(
        self,
        chat_id: Optional[int] = None,
        chat_type: ChatType = ChatType.GROUP,
        **kwargs: Any,
    ) -> DefaultResponse:
        """Fetches topics for a group or channel."""
        if chat_id is not None and "ex_peer" not in kwargs:
            kwargs["ex_peer"] = {"1": int(chat_type.value), "2": chat_id, "3": 0}
        return await self(GetTopics(**kwargs))

    async def archive_dialogs(self, ex_peers: List[Any]) -> DefaultResponse:
        """Archives one or more dialogs."""
        return await self(ArchiveDialogs(ex_peers=ex_peers))

    async def unarchive_dialogs(self, ex_peers: List[Any]) -> DefaultResponse:
        """Unarchives one or more dialogs."""
        return await self(UnArchiveDialogs(ex_peers=ex_peers))

    async def pin_dialogs(
        self, peers: List[Any], folder_id: Optional[int] = None
    ) -> DefaultResponse:
        """Pins dialogs globally or inside a specific folder."""
        return await self(PinDialogs(peers=peers, folder_id=folder_id))

    async def unpin_dialogs(
        self, peers: List[Any], folder_id: Optional[int] = None
    ) -> DefaultResponse:
        """Unpins dialogs globally or inside a specific folder."""
        return await self(UnpinDialogs(peers=peers, folder_id=folder_id))

    async def search_content(
        self,
        query: Any,
        content_type: Optional[Any] = None,
        load_more_state: Optional[Any] = None,
    ) -> DefaultResponse:
        """Searches message content across chats."""
        return await self(
            SearchContent(
                query=query,
                content_type=content_type,
                load_more_state=load_more_state,
            )
        )

    async def search_dialog(self, query: Any) -> DefaultResponse:
        """Searches dialogs by query."""
        return await self(SearchDialog(query=query))

    async def create_poll(
        self,
        poll_message: Any,
        expeer: Any,
        create_at: Optional[int] = None,
    ) -> DefaultResponse:
        """Creates a poll in a chat."""
        return await self(
            CreatePoll(
                poll_message=poll_message,
                create_at=create_at,
                expeer=expeer,
            )
        )

    async def vote_poll(
        self,
        poll_id: int,
        option_ids: List[int],
        is_retract: bool = False,
        vote_at: Optional[int] = None,
    ) -> DefaultResponse:
        """Casts or retracts a vote in a poll."""
        return await self(
            Vote(
                poll_id=poll_id,
                is_retract=is_retract,
                vote_at=vote_at,
                option_ids=option_ids,
            )
        )

    async def get_poll_results(self, **kwargs: Any) -> DefaultResponse:
        """Retrieves results for a poll."""
        return await self(GetPollResults(**kwargs))

    async def get_auth_sessions(self) -> DefaultResponse:
        """Lists active authenticated sessions for the account."""
        return await self(GetAuthSessions())

    async def terminate_session(self, **kwargs: Any) -> DefaultResponse:
        """Terminates a specific authenticated session."""
        return await self(TerminateSession(**kwargs))

    async def get_link_preview(self, url: str) -> DefaultResponse:
        """Fetches rich preview metadata for a URL."""
        call = GetLinkPreview(url=url)
        if self.transport == "android":
            return await self(call)
        await self._ensure_token_exists()
        return await self.session.post(call, just_bale_type=True, token=self.__token)

    async def load_avatars(self, user_id: int, access_hash: int = 0) -> Any:
        """Loads profile avatars for a user."""
        return await self(LoadAvatars(peer={"1": user_id, "2": access_hash}))

    # --- Meet & Calls (LiveKit Signaling) ---

    @staticmethod
    def _extract_meet_info(res: Any) -> Dict[str, Any]:
        """Extracts structured LiveKit/call metadata from a Bale Meet RPC response."""
        raw = res.model_dump(by_alias=True) if hasattr(res, "model_dump") else dict(res)
        call_obj = raw.get("1") if isinstance(raw.get("1"), dict) else raw
        ws_field = call_obj.get("4")
        ws_url = ws_field.get("1") if isinstance(ws_field, dict) else None
        return {
            "call_id": call_obj.get("1"),
            "room_id": call_obj.get("2"),
            "token": call_obj.get("3"),
            "ws_url": ws_url,
            "invite_url": call_obj.get("12"),
            "ttl": raw.get("2") if isinstance(raw.get("2"), int) else None,
            "raw": raw,
        }

    async def generate_call_link(
        self,
        is_public: Optional[bool] = None,
        call_id: Optional[int] = None,
        title: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Generates a Bale Meet call link and room."""
        res = await self(GenerateCallLink(is_public=is_public, call_id=call_id, title=title))
        return self._extract_meet_info(res)

    async def get_call_link_details(self, link_or_token: str) -> Dict[str, Any]:
        """Resolves details for a Bale Meet invite link (`https://meet.bale.ai/i/...` or token)."""
        token = link_or_token.strip().rstrip("/").split("/")[-1]
        res = await self(GetCallLinkDetails(session=token))
        return self._extract_meet_info(res)

    async def start_call(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.PRIVATE,
        video: bool = False,
    ) -> Dict[str, Any]:
        """Starts a 1-on-1 audio or video call."""
        peer = self._resolve_peer(self._build_chat(chat_id, chat_type))
        res = await self(
            StartCall(
                peer=peer,
                rid=generate_id(),
                video=video,
                live_kit_call={"1": True},
            )
        )
        return self._extract_meet_info(res)

    async def accept_call(self, call_id: int, invite_enable: Optional[bool] = None) -> Dict[str, Any]:
        """Accepts an incoming call by `call_id`."""
        res = await self(AcceptCall(call_id=call_id, invite_enable=invite_enable))
        return self._extract_meet_info(res)

    async def discard_call(
        self,
        call_id: int,
        duration: int = 0,
        reason: int = 0,
        call_type: int = 1,
    ) -> DefaultResponse:
        """Declines or ends a 1-on-1 call."""
        return await self(
            DiscardCall(call_id=call_id, duration=duration, reason=reason, type=call_type)
        )

    async def start_group_call(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.GROUP,
        video: bool = False,
        mode: int = 1,
        invitees: Optional[List[int]] = None,
    ) -> Dict[str, Any]:
        """Starts a group/channel call and returns LiveKit connection credentials."""
        peer = self._resolve_peer(self._build_chat(chat_id, chat_type))
        inv = [{"1": 1, "2": uid} for uid in (invitees or [])] or None
        res = await self(
            StartGroupCall(
                peer=peer,
                random_id=generate_id(),
                video=video,
                mode=mode,
                invitees=inv,
            )
        )
        return self._extract_meet_info(res)

    async def join_group_call(
        self,
        call_id: int,
        name: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Joins an active group/Meet call and returns LiveKit `ws_url` + `token`."""
        res = await self(JoinGroupCall(call_id=call_id, name=name))
        return self._extract_meet_info(res)

    async def leave_group_call(self, call_id: int, end: bool = False) -> DefaultResponse:
        """Leaves (or ends, if `end=True`) a group/Meet call."""
        return await self(LeaveGroupCall(call_id=call_id, end=end))

    async def get_group_call(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.GROUP,
    ) -> Dict[str, Any]:
        """Fetches active call info for a group or channel."""
        peer = self._resolve_peer(self._build_chat(chat_id, chat_type))
        res = await self(GetGroupCall(peer=peer))
        return self._extract_meet_info(res)

    async def get_ongoing_calls(self, page_number: int = 1, page_size: int = 20) -> Any:
        """Lists currently active/ongoing calls."""
        return await self(GetOngoingCalls(page_number=page_number, page_size=page_size))

    async def get_call_logs(self, page_number: int = 1, page_size: int = 20) -> Any:
        """Fetches recent call logs."""
        return await self(GetCallLogs(page_number=page_number, page_size=page_size))

    async def delete_call_logs(
        self,
        call_ids: Optional[List[int]] = None,
        delete_all: bool = False,
    ) -> DefaultResponse:
        """Deletes specific call logs or clears all call logs."""
        return await self(DeleteCallLogs(call_ids=call_ids, all=delete_all))

    async def get_call_state(self, call_id: int) -> Any:
        """Retrieves the current state of a call."""
        return await self(GetCallState(call_id=call_id))

    async def invite_to_call(self, call_id: int, user_ids: List[int]) -> DefaultResponse:
        """Invites users to an active call."""
        invitees = [{"1": 1, "2": uid} for uid in user_ids]
        return await self(InviteToCall(call_id=call_id, invitees=invitees))

    async def send_call_reaction(self, call_id: int, reaction: str) -> DefaultResponse:
        """Sends an emoji reaction inside an active call."""
        return await self(SendCallReaction(call_id=call_id, reaction=reaction))

    async def raise_hand(self, call_id: int, raised: bool = True) -> DefaultResponse:
        """Raises or lowers hand inside an active Bale Meet call."""
        if raised:
            return await self(TakeCallAction(call_id=call_id, raise_hand={"1": True}))
        return await self(TakeCallAction(call_id=call_id, lower_hand={"1": True}))

    async def mute_participant(
        self,
        call_id: int,
        identity: str,
        track_id: Optional[str] = None,
        revoke_publish: bool = False,
    ) -> DefaultResponse:
        """Mutes a participant in a call (for hosts/admins)."""
        return await self(
            MuteParticipant(
                call_id=call_id,
                identity=identity,
                track_id=track_id,
                revoke_publish_permission=revoke_publish,
            )
        )

    async def remove_call_participant(
        self,
        call_id: int,
        identity: str,
        block_from_call: bool = False,
    ) -> DefaultResponse:
        """Removes (and optionally blocks) a participant from a call."""
        return await self(
            RemoveParticipant(
                call_id=call_id,
                identity=identity,
                block_from_call=block_from_call,
            )
        )

    # --- Scheduler (Scheduled Messages) ---

    async def schedule_task(
        self,
        chat_id: int,
        scheduled_at_ms: int,
        payload: Any,
        chat_type: ChatType = ChatType.PRIVATE,
    ) -> Any:
        """Schedules a message/task for future delivery at `scheduled_at_ms`."""
        peer_type = self._resolve_peer_type(chat_type)
        ex_peer = {"1": int(peer_type.value if hasattr(peer_type, "value") else peer_type), "2": chat_id}
        return await self(
            ScheduleTask(
                ex_peer=ex_peer,
                scheduled_at={"1": scheduled_at_ms},
                payload=payload,
            )
        )

    async def list_scheduled_tasks(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.PRIVATE,
        task_type: Optional[int] = None,
        status: Optional[int] = None,
    ) -> Any:
        """Lists scheduled tasks/messages for a chat."""
        peer_type = self._resolve_peer_type(chat_type)
        ex_peer = {"1": int(peer_type.value if hasattr(peer_type, "value") else peer_type), "2": chat_id}
        return await self(ListTasks(ex_peer=ex_peer, type=task_type, status=status))

    async def reschedule_task(
        self,
        task_id: int,
        scheduled_at_ms: int,
        payload: Any = None,
    ) -> Any:
        """Reschedules an existing scheduled task."""
        return await self(
            ReScheduleTask(
                task_id=task_id,
                scheduled_at={"1": scheduled_at_ms},
                payload=payload,
            )
        )

    async def unschedule_tasks(self, task_ids: List[int]) -> DefaultResponse:
        """Cancels/removes scheduled tasks by their IDs."""
        return await self(UnScheduleTask(task_i_ds=task_ids))

    async def execute_scheduled_task_now(self, task_id: int) -> DefaultResponse:
        """Executes a scheduled task immediately."""
        return await self(ExecuteTaskNow(task_id=task_id))

    async def get_peers_with_scheduled_tasks(self) -> Any:
        """Lists peers that currently have scheduled tasks."""
        return await self(PeersWithScheduleTask())

    # --- Shared Media ---

    async def get_active_shared_media(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.PRIVATE,
        topic_id: Optional[int] = None,
    ) -> Any:
        """Gets available shared media categories/counts in a chat."""
        peer_type = self._resolve_peer_type(chat_type)
        ex_peer = {"1": int(peer_type.value if hasattr(peer_type, "value") else peer_type), "2": chat_id}
        return await self(
            GetActiveSharedMedia(
                ex_peer=ex_peer,
                topic_id={"1": topic_id} if topic_id is not None else None,
            )
        )

    async def load_shared_media(
        self,
        chat_id: int,
        chat_type: ChatType = ChatType.PRIVATE,
        content_type: int = 1,
        date_ms: Optional[int] = None,
        load_mode: int = 2,
        limit: int = 20,
        topic_id: Optional[int] = None,
    ) -> Any:
        """Loads shared media items (photos, videos, files, links, audio) for a chat."""
        peer_type = self._resolve_peer_type(chat_type)
        ex_peer = {"1": int(peer_type.value if hasattr(peer_type, "value") else peer_type), "2": chat_id}
        return await self(
            LoadMedia(
                ex_peer=ex_peer,
                date={"1": date_ms} if date_ms is not None else None,
                content_type=content_type,
                load_mode=load_mode,
                minimum_results=limit,
                topic_id={"1": topic_id} if topic_id is not None else None,
            )
        )

    # --- TLDR & Turing AI ---

    async def get_link_summary(self, url: str) -> Any:
        """Summarizes a webpage/URL using Bale's TLDR AI service."""
        return await self(GetLinkSummary(url=url))

    async def get_voice_transcript(
        self,
        chat_id: int,
        message_id: int,
        voice: Any = None,
        chat_type: ChatType = ChatType.PRIVATE,
    ) -> Any:
        """Requests speech-to-text transcription for a voice message via Turing AI."""
        peer = self._resolve_peer(self._build_chat(chat_id, chat_type))
        return await self(
            GetTranscript(
                voice=voice,
                out_peer=peer,
                message_id={"1": message_id},
            )
        )

    # --- Magazine (Vitrin) ---

    async def load_magazine_categories(self) -> Any:
        """Loads Bale Magazine (Vitrin) categories."""
        return await self(LoadCategories())

    async def load_magazine_feed(self, load_more_state: Any = None) -> Any:
        """Loads Bale Magazine (Vitrin) main feed messages."""
        return await self(LoadFeedMessages(load_more_state=load_more_state))

    async def load_magazine_category_feed(
        self,
        category_id: int,
        load_more_state: Any = None,
    ) -> Any:
        """Loads Bale Magazine messages for a specific category ID."""
        return await self(
            LoadCategoryFeedMessages(
                category_id=category_id,
                load_more_state=load_more_state,
            )
        )

    async def get_similar_posts(self, message: Any, load_more_state: Any = None) -> Any:
        """Fetches Magazine posts similar to a given message."""
        return await self(GetSimilarPosts(message=message, load_more_state=load_more_state))

    async def get_my_magazine_upvotes(self) -> Any:
        """Lists posts upvoted by the current user in Magazine."""
        return await self(GetMyUpvotes())

    async def set_post_interest(self, message: Any, interest: int) -> DefaultResponse:
        """Sets interest feedback on a Magazine post."""
        return await self(SetPostInterest(message=message, interest=interest))

    # --- Top Peers ---

    async def get_top_peers(self) -> Any:
        """Fetches frequently contacted / top peers."""
        return await self(GetTopPeer())

    async def remove_top_peer(self, chat_id: int, chat_type: ChatType = ChatType.PRIVATE) -> DefaultResponse:
        """Removes a peer from top-peer suggestions."""
        peer = self._resolve_peer(self._build_chat(chat_id, chat_type))
        return await self(RemovePeer(peer=peer))

    # --- Group Avatars ---

    async def load_group_avatars(self, chat_id: int) -> Any:
        """Loads avatar history/metadata for a group or channel."""
        peer = {"1": chat_id, "2": 0}
        return await self(LoadGroupAvatars(peer=peer))

    async def remove_group_avatar(
        self,
        chat_id: int,
        avatar_id: Optional[int] = None,
    ) -> DefaultResponse:
        """Removes a group/channel avatar."""
        peer = {"1": chat_id, "2": 0}
        return await self(
            RemoveGroupAvatar(
                group_peer=peer,
                rid=generate_id(),
                avatar_id={"1": avatar_id} if avatar_id is not None else None,
            )
        )

    # --- Mini Apps (Appzar) ---

    async def get_bot_menu_button(self, bot_user_id: int) -> Any:
        """Fetches the Mini App menu button configuration for a bot."""
        return await self(GetMenuButton(bot_user_id=bot_user_id))

    async def get_mini_app_url(
        self,
        bot_user_id: int,
        screen_mode: int = 1,
        theme_params: Any = None,
    ) -> Any:
        """Generates an authenticated Mini App URL for a Bale bot."""
        return await self(
            GetMiniAppUrl(
                bot_user_id=bot_user_id,
                screen_mode=screen_mode,
                theme_params=theme_params,
                main={"1": True},
            )
        )

    # --- Bills, Charnet, Gold Wallet, Kifpool & Sarrafi ---

    async def get_bill_menu(self) -> Any:
        """Retrieves available bill payment categories."""
        return await self(GetBillMenu())

    async def get_saved_bills(self, count: int = 20, page: int = 1) -> Any:
        """Lists saved utility bills."""
        return await self(GetSavedBills(count=count, page=page))

    async def get_bill_history(self, count: int = 20, page: int = 1) -> Any:
        """Lists recent bill payment history."""
        return await self(GetBillHistory(count=count, page=page))

    async def inquiry_bill(self, bill_type: int, bill_parameters: Any) -> Any:
        """Inquires a utility bill amount/status without paying."""
        return await self(InquiryBill(bill_type=bill_type, bill_parameters=bill_parameters))

    async def get_available_charges(self, operator: int = 1, charge_type: int = 1) -> Any:
        """Lists available mobile top-up charges for an operator."""
        return await self(GetAvailableCharges(operator=operator, charge_type=charge_type))

    async def get_internet_bundles(self, operator: int = 1, sim_type: int = 1) -> Any:
        """Lists available mobile internet bundles."""
        return await self(GetInternetBundleList(operator_type=operator, sim_card_type=sim_type))

    async def get_gold_balance(self) -> Any:
        """Retrieves Gold Wallet balance."""
        return await self(GetBalance())

    async def get_fix_income_balance(self) -> Any:
        """Retrieves fixed-income wallet balance."""
        return await self(GetFixIncomeBalance())

    async def get_kifpool_credit(self, kifpool_id: Optional[str] = None) -> Any:
        """Retrieves Kifpool credit/balance."""
        return await self(GetCredit(kifpool_id=kifpool_id))

    async def get_sarrafi_tickers(self) -> Any:
        """Retrieves Bale Sarrafi market tickers."""
        return await self(GetTickers())

    async def get_sarrafi_depth(self, symbol: int, limit: int = 10) -> Any:
        """Retrieves Bale Sarrafi orderbook depth for a symbol."""
        return await self(GetDepth(symbol=symbol, limit=limit))

    # --- Stickers & Saved GIFs ---

    async def get_saved_gifs(self, offset: Any = None) -> Any:
        """Retrieves saved GIFs for the active user."""
        return await self(GetSavedGifs(offset=offset))

    async def add_saved_gif(self, gif: Any, thumb: Optional[bytes] = None, mime_type: Any = None) -> DefaultResponse:
        """Saves a GIF to the user's saved GIFs."""
        return await self(AddGif(gif=gif, thumb=thumb, mime_type=mime_type))

    async def remove_saved_gif(self, gif: Any) -> DefaultResponse:
        """Removes a GIF from the user's saved GIFs."""
        return await self(RemoveGif(gif=gif))

    async def load_own_stickers(self, offset: Any = None) -> Any:
        """Loads sticker packs owned/added by the current user."""
        return await self(LoadOwnStickers(offset=offset))

    async def load_sticker_collection(self, collection_id: int, access_hash: int) -> Any:
        """Loads a sticker collection by ID and access_hash."""
        return await self(LoadStickerCollection(id=collection_id, access_hash=access_hash))

    async def add_sticker_pack(self, pack_id: int) -> DefaultResponse:
        """Adds a sticker pack to the user's account."""
        return await self(AddStickerPack(id=pack_id))

    async def remove_sticker_pack(self, pack_id: int) -> DefaultResponse:
        """Removes a sticker pack from the user's account."""
        return await self(RemoveStickerPack(id=pack_id))

    # --- Extended Search ---

    async def search_media(
        self,
        query: str,
        date_ms: Optional[int] = None,
        load_mode: int = 2,
    ) -> Any:
        """Searches media across Bale."""
        return await self(
            SearchMedia(
                query={"1": query},
                date={"1": date_ms} if date_ms is not None else None,
                load_mode=load_mode,
            )
        )

    async def search_members(
        self,
        chat_id: int,
        query: str = "",
        chat_type: ChatType = ChatType.GROUP,
        load_more_state: Any = None,
    ) -> Any:
        """Searches members inside a group or channel."""
        peer_type = self._resolve_peer_type(chat_type)
        ex_peer = {"1": int(peer_type.value if hasattr(peer_type, "value") else peer_type), "2": chat_id}
        return await self(
            SearchMembers(
                query=query,
                ex_peer=ex_peer,
                load_more_state=load_more_state,
            )
        )

    async def get_channel_top_hashtags(self, chat_id: int) -> Any:
        """Fetches top hashtags for a channel."""
        peer = self._resolve_peer(self._build_chat(chat_id, ChatType.CHANNEL))
        return await self(GetChannelTopHashtags(peer=peer))

    async def recommend_peers(self, ex_peer_type: int = 2) -> Any:
        """Fetches recommended peers/channels."""
        return await self(RecommendPeer(ex_peer_type=ex_peer_type))

    async def search_market(self, query: str, load_more_state: Any = None) -> Any:
        """Searches Bale Market."""
        return await self(SearchMarket(query=query, load_more_state=load_more_state))

    async def search_market_popular(self) -> Any:
        """Fetches popular items/queries in Bale Market."""
        return await self(SearchMarketPopular())

    # --- Personal Finance Manager (PFM) ---

    async def get_pfm_accounts(self) -> Any:
        """Lists bank/PFM accounts linked to the user."""
        return await self(GetUserAccounts())

    async def get_pfm_tags(self, tag_type: Optional[int] = None) -> Any:
        """Lists PFM transaction tags."""
        return await self(GetUserTags(get_user_tag_type=tag_type))

    async def load_pfm_transactions(
        self,
        account_number: Optional[int] = None,
        limit: int = 20,
        load_mode: int = 2,
    ) -> Any:
        """Loads PFM transactions for an account."""
        return await self(
            LoadTransactions(
                account_number=account_number,
                limit=limit,
                load_mode=load_mode,
            )
        )

    # --- Message Stream, Passport, Ramz & Ghasedak Sync ---

    async def receive_message_stream(self, **kwargs: Any) -> Any:
        """Receives a streaming AI/bot message chunk."""
        return await self(ReceiveMessageStream(**kwargs))

    async def cancel_message_stream(self, **kwargs: Any) -> DefaultResponse:
        """Cancels an active streaming message."""
        return await self(CancelMessageStream(**kwargs))

    async def get_passport_info(self, **kwargs: Any) -> Any:
        """Retrieves Bale Passport verification/profile info."""
        return await self(GetPassportInfo(**kwargs))

    async def has_passport_info(self) -> Any:
        """Checks whether the user has Bale Passport info saved."""
        return await self(HasPassportInfo())

    async def get_passport_groups(self, **kwargs: Any) -> Any:
        """Lists Bale Passport form/field groups."""
        return await self(GetPassportGroupList(**kwargs))

    async def check_ramz_password_set(self) -> Any:
        """Checks whether Bale Ramz secondary password is configured."""
        return await self(CheckPasswordSet())

    async def get_diff(self, states: Optional[List[Any]] = None) -> Any:
        """Fetches incremental state difference via Ghasedak sync."""
        return await self(GetDiff(states=states))

    async def get_routes_states(self, group_ids: Optional[List[int]] = None) -> Any:
        """Fetches sync route states for groups."""
        peers = [{"1": 2, "2": gid} for gid in (group_ids or [])] or None
        return await self(GetRoutesStates(group_peers=peers))

    # --- Bots & Inline Queries (Ketf) ---

    async def get_inline_bot_results(
        self,
        bot_user_id: int,
        query: str = "",
        chat_id: Optional[int] = None,
        chat_type: ChatType = ChatType.PRIVATE,
        offset: str = "",
    ) -> Any:
        """Queries an inline bot for inline results."""
        peer = (
            self._resolve_peer(self._build_chat(chat_id, chat_type))
            if chat_id is not None
            else None
        )
        return await self(
            GetInlineBotResults(
                query=query,
                peer=peer,
                bot_user_id=bot_user_id,
                offset=offset,
            )
        )

    async def get_bot_info(self, bot_user_id: int) -> Any:
        """Fetches bot info via Ketf service."""
        return await self(GetBotInfo(bot_user_id=bot_user_id))

    async def get_my_bots(self, pagination: Any = None) -> Any:
        """Lists bots owned/managed by the current user."""
        return await self(GetBots(pagination=pagination))

    # --- Channel & Group Recommendations ---

    async def get_channel_recommendations(self) -> Any:
        """Fetches recommended channels."""
        return await self(GetChannelRecommendations())

    async def get_group_recommendations(self, source: int = 1) -> Any:
        """Fetches recommended groups."""
        return await self(GetGroupsRecommendation(source=source))

    async def get_related_channels(self, chat_id: int) -> Any:
        """Fetches channels related to a given channel."""
        return await self(GetRelatedChannels(ex_peer={"1": 2, "2": chat_id}))

    async def get_related_groups(self, chat_id: int) -> Any:
        """Fetches groups related to a given group."""
        return await self(GetRelatedGroups(ex_peer={"1": 2, "2": chat_id}))

    # --- Thread Updates (MavizStream) ---

    async def subscribe_thread_updates(self, **kwargs: Any) -> DefaultResponse:
        """Subscribes to live comment/thread updates."""
        return await self(SubscribeToThreadUpdates(**kwargs))

    async def unsubscribe_thread_updates(self, **kwargs: Any) -> DefaultResponse:
        """Unsubscribes from live comment/thread updates."""
        return await self(UnsubscribeFromThreadUpdates(**kwargs))

    # --- Bot Showcase (Garson & Timche) ---

    async def get_categorized_bots(self, **kwargs: Any) -> Any:
        """Lists categorized bots from Garson."""
        return await self(GetCategorizedBots(**kwargs))

    async def get_bots_by_category(self, category_id: int, **kwargs: Any) -> Any:
        """Lists bots in a specific Garson category."""
        return await self(GetBotsByCategory(category_id=category_id, **kwargs))

    async def get_timche_home(self) -> Any:
        """Fetches Timche bot store home page."""
        return await self(GetHomePage())

    async def get_timche_bot_page(self, bot_id: int) -> Any:
        """Fetches a bot's Timche store page."""
        return await self(GetBotPage(bot_id=bot_id))

    # --- Gold Gift Packet & Organizations ---

    async def send_gold_gift_packet(self, **kwargs: Any) -> Any:
        """Sends a Gold Gift Packet."""
        return await self(SendGoldGiftPacket(**kwargs))

    async def open_gold_gift_packet(self, **kwargs: Any) -> Any:
        """Opens a Gold Gift Packet."""
        return await self(OpenGoldGiftPacket(**kwargs))

    async def get_organization_info(self) -> Any:
        """Fetches organization profile info for the active account."""
        return await self(GetUserOrganizationInfo())

    async def get_organization_contacts(self) -> Any:
        """Fetches organizational contacts for the active account."""
        return await self(GetUserOrganizationalContacts())

    # --- Standard Client Lifecycle Helpers ---

    async def reply_naturally(
        self,
        message: Union[Message, InfoMessage, OtherMessage],
        text: str,
        *,
        typing_delay: Optional[float] = None,
        mark_read: bool = True,
        **kwargs: Any,
    ) -> MessageResponse:
        """
        Replies to a message following normal client lifecycle behavior:
        marks chat read (optional), sends typing indicator, pauses briefly,
        stops typing, and sends the reply.
        """
        chat = getattr(message, "chat", None)
        chat_id = getattr(message, "chat_id", None) or (
            getattr(chat, "id", None) if chat is not None else None
        )
        chat_type = getattr(message, "chat_type", None) or (
            getattr(chat, "type", ChatType.PRIVATE)
            if chat is not None
            else ChatType.PRIVATE
        )
        if chat_id is None:
            raise ValueError("Cannot determine chat_id from message")

        if mark_read:
            msg_date = getattr(message, "date", None)
            if msg_date is not None:
                with suppress(Exception):
                    await self.seen_chat(
                        chat_id=chat_id,
                        chat_type=chat_type,
                        message_date=msg_date,
                    )

        with suppress(Exception):
            await self.start_typing(chat_id=chat_id, chat_type=chat_type)

        delay = (
            typing_delay
            if typing_delay is not None
            else min(2.0, max(0.35, len(text) * 0.025))
        )
        if delay > 0:
            await asyncio.sleep(delay)

        with suppress(Exception):
            await self.stop_typing(chat_id=chat_id, chat_type=chat_type)

        return await self.send_message(
            text=text,
            chat_id=chat_id,
            chat_type=chat_type,
            reply_to=message,
            **kwargs,
        )

    @asynccontextmanager
    async def group_call_session(
        self,
        call_id: int,
        *,
        name: Optional[str] = None,
        poll_interval: Optional[float] = 15.0,
        end_on_exit: bool = False,
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """
        Async context manager that joins a group/Meet call, optionally polls
        `get_call_state` in the background, and always leaves cleanly on exit.
        """
        info = await self.join_group_call(call_id=call_id, name=name)
        poll_task: Optional[asyncio.Task[Any]] = None

        async def _poll_loop() -> None:
            while True:
                await asyncio.sleep(poll_interval or 15.0)
                with suppress(Exception):
                    await self.get_call_state(call_id)

        if poll_interval and poll_interval > 0:
            poll_task = asyncio.create_task(_poll_loop())

        try:
            yield info
        finally:
            if poll_task is not None:
                poll_task.cancel()
                with suppress(asyncio.CancelledError):
                    await poll_task
            with suppress(Exception):
                await self.leave_group_call(call_id=call_id, end=end_on_exit)

    async def _post_raw_grpc(self, service: str, method: str, payload: bytes) -> bytes:
        """Posts raw protobuf bytes on either Android TCP+TLS or Web gRPC-Web."""
        if self.transport == "android" and isinstance(self.session, ActorTcpSession):
            from .session.actor_tcp import PROTO_RPC_OK_HEADER, unwrap_response_proto

            resp = await self.session.call_proto_rpc(f"/{service}/{method}", payload)
            if not resp.is_ok:
                raise BaleError(resp.error_message or resp.error_tag, resp.code_or_header)
            if resp.code_or_header == PROTO_RPC_OK_HEADER and resp.data:
                return unwrap_response_proto(resp.data)
            return resp.data
        await self._ensure_token_exists()
        import aiohttp
        from ..utils.grpc_post import add_header, clean_grpc

        from .session.base import default_web_user_agent

        url = f"{self.session.post_url}/{service}/{method}"
        effective_ua = (
            getattr(self.session, "user_agent", None)
            or self._user_agent
            or default_web_user_agent()
        )
        headers = {
            "User-Agent": effective_ua,
            "Origin": "https://web.bale.ai",
            "content-type": "application/grpc-web+proto",
            "Cookie": f"access_token={self.__token}",
        }
        if hasattr(self.session, "_get_meta"):
            headers.update(
                {k[0].upper() + k[1:]: v for k, v in self.session._get_meta().items()}
            )
        async with aiohttp.ClientSession() as http:
            async with http.post(
                url, headers=headers, data=add_header(payload), proxy=self._proxy
            ) as resp:
                content = await resp.read()
                grpc_msg = resp.headers.get("grpc-message")
                if grpc_msg is not None:
                    grpc_status = resp.headers.get("grpc-status")
                    raise BaleError(grpc_msg, int(grpc_status) if grpc_status and grpc_status.isdigit() else -1)
                return clean_grpc(content) if content else b""

    async def schedule_message(
        self,
        chat_id: int,
        text: str,
        scheduled_at: int,
        *,
        chat_type: ChatType = ChatType.GROUP,
        access_hash: int = 0,
        random_id: Optional[int] = None,
    ) -> int:
        """
        Schedules a text message directly on Bale's server (`bale.schedule.v1.Scheduler/ScheduleTask`)
        using exact protobuf encoding (avoids `blackboxprotobuf` nested wire-type errors).

        Returns:
            int: The created server-side `task_id`.
        """
        from ..methods.scheduler import encode_schedule_text_task
        from ..utils.protobuf import ProtoBuf, _read_varint

        payload = encode_schedule_text_task(
            peer_type=int(chat_type.value),
            peer_id=chat_id,
            text=text,
            scheduled_at_seconds=int(scheduled_at),
            access_hash=access_hash,
            random_id=random_id,
        )
        raw = await self._post_raw_grpc("bale.schedule.v1.Scheduler", "ScheduleTask", payload)
        if not raw:
            return 0
        decoded = ProtoBuf().decode(raw)
        if isinstance(decoded, dict) and "1" in decoded:
            return int(decoded["1"])
        # Fallback direct varint read for field 1
        tag, n = _read_varint(raw, 0)
        if (tag >> 3) == 1 and (tag & 0x7) == 0:
            val, _ = _read_varint(raw, n)
            return int(val)
        return 0

    async def unschedule_task(self, task_id: int) -> None:
        """Cancels a previously scheduled Bale task by `task_id`."""
        from ..methods.scheduler import _pb_varint

        await self._post_raw_grpc(
            "bale.schedule.v1.Scheduler", "UnScheduleTask", _pb_varint(1, int(task_id))
        )

    async def list_scheduled_tasks(
        self,
        chat_id: int,
        *,
        chat_type: ChatType = ChatType.GROUP,
        access_hash: int = 0,
    ) -> bytes:
        """Lists scheduled tasks for a peer (`bale.schedule.v1.Scheduler/ListTasks`)."""
        from ..methods.scheduler import _pb_bytes, _pb_varint

        ex_peer = _pb_varint(1, int(chat_type.value)) + _pb_varint(2, chat_id) + _pb_varint(3, access_hash)
        return await self._post_raw_grpc(
            "bale.schedule.v1.Scheduler", "ListTasks", _pb_bytes(1, ex_peer)
        )


