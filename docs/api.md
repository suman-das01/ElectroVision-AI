# Local API

```sh
curl http://127.0.0.1:5000/health
curl -F "image=@product.jpg" http://127.0.0.1:5000/analyze
```

Health returns status, device and gemini_enabled. Send one image using multipart field image. A missing field or unreadable image returns HTTP 400 with an error string.

Analysis returns product_category, product_description, confidence_score (a percent string), keywords (a list) and brand_detection (an object). The optional provider may receive the image when enabled. Use non-sensitive sample images. Verify extracted specifications manually.
