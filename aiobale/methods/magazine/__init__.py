from .upvote_post import UpvotePost
from .revoke_upvoted_post import RevokeUpvotedPost
from .get_message_upvoters import GetMessageUpvoters


__all__ = (
    "UpvotePost",
    "RevokeUpvotedPost",
    "GetMessageUpvoters",
    "GetMyUpvotes",
    "GetSimilarPosts",
    "LoadCategories",
    "LoadCategoryFeedMessages",
    "LoadFeedMessages",
    "LoadInternalFeedMessages",
    "SetPostInterest",
)

# --- Extended auto-extracted methods ---
from .extended import (
    GetMyUpvotes,
    GetSimilarPosts,
    LoadCategories,
    LoadCategoryFeedMessages,
    LoadFeedMessages,
    LoadInternalFeedMessages,
    SetPostInterest,
)
