import json
import base64
import io, os
from PIL import Image
import pytesseract

# Path to the tesseract binary
pytesseract.pytesseract.tesseract_cmd = "/usr/bin/tesseract"

# Parent of the 'tessdata' folder
os.environ["TESSDATA_PREFIX"] = "/usr/share/tesseract-ocr/5/tessdata"


def init_context(context):
    context.logger.info("PyTesseract OCR initialized")

def handler(context, event):
    try:
        body = json.loads(event.body)
    except Exception:
        body = event.body

    if "image" not in body:
        return context.Response(body="Missing 'image' key", status_code=400)

    try:
        image_data = base64.b64decode(body["image"])
        img = Image.open(io.BytesIO(image_data))
    except Exception as e:
        context.logger.error(f"Image decoding error: {str(e)}")
        return context.Response(body="Invalid image data", status_code=400)

    try:
        languges = 'eng+hin'
        data = pytesseract.image_to_data(img,  lang=languges, output_type=pytesseract.Output.DICT)
    except Exception as e:
        context.logger.error(f"OCR error: {str(e)}")
        return context.Response(body="OCR failed", status_code=500)

    results = []
    for i in range(len(data.get("text", []))):
        text = data["text"][i].strip()
        if not text:
            continue
        x, y, w, h = data["left"][i], data["top"][i], data["width"][i], data["height"][i]
        results.append({
            "label_id": 1,
            "label": "text",
            "type": "rectangle",
            "points": [x, y, x + w, y + h],
            "attributes": [{"name": "transcription", "value": text}],
        })

    return context.Response(
        body=json.dumps(results),
        headers={"Content-Type": "application/json"},
        status_code=200
    )

