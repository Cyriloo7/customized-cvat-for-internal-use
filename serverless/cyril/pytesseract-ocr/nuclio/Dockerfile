FROM python:3.11

# Install Tesseract + all languages via apt
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      tesseract-ocr \
      tesseract-ocr-all \
      libglib2.0-0 libsm6 libxext6 libxrender-dev && \
    rm -rf /var/lib/apt/lists/*

# Install Python OCR/image libs
RUN pip install --no-cache-dir \
      pytesseract Pillow opencv-python-headless

# Tell Tesseract where to find tessdata
ENV TESSDATA_PREFIX=/usr/share/tesseract-ocr/5/tessdata

# (Optional) verify languages at build time
RUN tesseract --list-langs

# Add your Nuclio/app code
ADD . /opt/nuclio
WORKDIR /opt/nuclio
ENV PYTHONPATH=/opt/nuclio
ENTRYPOINT ["python", "main.py"]
