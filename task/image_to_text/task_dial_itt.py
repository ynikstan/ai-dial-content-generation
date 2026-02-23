import asyncio
from io import BytesIO
from pathlib import Path

from task._models.custom_content import Attachment, CustomContent
from task._utils.constants import API_KEY, DIAL_URL, DIAL_CHAT_COMPLETIONS_ENDPOINT
from task._utils.bucket_client import DialBucketClient
from task._utils.model_client import DialModelClient
from task._models.message import Message
from task._models.role import Role


async def _put_image() -> Attachment:
    file_name = 'dialx-banner.png'
    image_path = Path(__file__).parent.parent.parent / file_name
    mime_type_png = 'image/png'
    # TODO:
    #  1. Create DialBucketClient
    #  2. Open image file
    #  3. Use BytesIO to load bytes of image
    #  4. Upload file with client
    #  5. Return Attachment object with title (file name), url and type (mime type)
    
    img = BytesIO()
    with open(image_path, "rb") as f:
        img.write(f.read())

    async with DialBucketClient(API_KEY, DIAL_URL) as bucket:
        resp = await bucket.put_file(file_name, mime_type_png, img)

    return Attachment(title=file_name, type=mime_type_png, url=resp['url'])


def start() -> None:
    # TODO:
    #  1. Create DialModelClient
    #  2. Upload image (use `_put_image` method )
    #  3. Print attachment to see result
    #  4. Call chat completion via client with list containing one Message:
    #    - role: Role.USER
    #    - content: "What do you see on this picture?"
    #    - custom_content: CustomContent(attachments=[attachment])
    #  ---------------------------------------------------------------------------------------------------------------
    #  Note: This approach uploads the image to DIAL bucket and references it via attachment. The key benefit of this
    #        approach that we can use Models from different vendors (OpenAI, Google, Anthropic). The DIAL Core
    #        adapts this attachment to Message content in appropriate format for Model.
    #  TRY THIS APPROACH WITH DIFFERENT MODELS!
    #  Optional: Try upload 2+ pictures for analysis
    

    att = asyncio.run(_put_image())
    print(att)

    dn = 'gpt-4o'
    cl = DialModelClient(DIAL_CHAT_COMPLETIONS_ENDPOINT, dn, API_KEY)
    cl.get_completion(
        messages = [
            Message(role=Role.USER, content='What is written on image?',
                custom_content=CustomContent(attachments=[att])
            )
        ]
    )


start()
