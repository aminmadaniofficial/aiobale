import pytest
from aiobale.types import (
    TextStory,
    TextStoryConfig,
    MediaStory,
    QuotedStory,
    QuotedMessage,
    Peer,
    IntValue,
    TextMessage,
    MessageContent,
)
from aiobale.enums import ChatType
from aiobale.methods.story import (
    AddStory,
    AddChannelStory,
    GetStories,
    GetAllStories,
    GetStoryById,
    ReactToStory,
    RemoveStory,
    GetViewers,
)
from aiobale.types.responses.story import (
    StoryIdResponse,
    StoriesResponse,
    AllStoriesResponse,
    StoryDetailsResponse,
    StoryViewersResponse,
)


def test_text_story_serialization():
    config = TextStoryConfig(text_font="Vazir", background_color="#ff5722", text_color="#000000")
    story = TextStory(text="سلام دنیا!", config=config)
    dumped = story.model_dump(by_alias=True)

    assert dumped["1"] == "سلام دنیا!"
    assert dumped["2"]["1"] == "Vazir"
    assert dumped["2"]["2"] == "#ff5722"
    assert dumped["2"]["3"] == "#000000"


def test_add_story_method():
    story = TextStory(text="تست استوری")
    add_call = AddStory(text_story=story, tag_ids=[1, 2, 3])
    payload = add_call.model_dump(by_alias=True, exclude_none=True)

    assert add_call.__service__ == "bale.story.v1.Story"
    assert add_call.__method__ == "AddStory"
    assert payload["2"]["1"] == "تست استوری"
    assert payload["10"] == [1, 2, 3]


def test_react_to_story_method():
    call = ReactToStory(story_id="story_12345", reaction="❤")
    payload = call.model_dump(by_alias=True, exclude_none=True)

    assert call.__service__ == "bale.story.v1.Story"
    assert call.__method__ == "ReactToStory"
    assert payload["1"] == "story_12345"
    assert payload["2"] == "❤"


def test_remove_story_method():
    call = RemoveStory(story_id="story_12345")
    payload = call.model_dump(by_alias=True, exclude_none=True)

    assert call.__service__ == "bale.story.v1.Story"
    assert call.__method__ == "RemoveStory"
    assert payload["1"] == "story_12345"


def test_quoted_story_in_quoted_message():
    owner = Peer(id=123456, type=ChatType.PRIVATE)
    quoted_story = QuotedStory(story_id="st_999", owner=owner)
    quoted_msg = QuotedMessage(
        message_id=IntValue(value=100),
        sender_id=123456,
        date=1700000000,
        content=MessageContent(text_message=TextMessage(value="در جواب استوری")),
        peer=owner,
        story=quoted_story,
    )

    dumped = quoted_msg.model_dump(by_alias=True, exclude_none=True)
    assert "100" in dumped
    assert dumped["100"]["1"] == "st_999"
    assert dumped["100"]["2"]["2"] == 123456


def test_story_responses_parsing():
    id_res = StoryIdResponse.model_validate({"1": "st_generated_id"})
    assert id_res.story_id == "st_generated_id"

    viewers_res = StoryViewersResponse.model_validate({
        "1": [{"1": "❤", "2": 98765, "3": 1700000100}],
        "2": 150,
        "3": 42
    })
    assert viewers_res.view_count == 150
    assert viewers_res.like_count == 42
    assert len(viewers_res.viewers) == 1
    assert viewers_res.viewers[0].user_id == 98765
    assert viewers_res.viewers[0].reaction == "❤"
