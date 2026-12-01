# Corg.ly API: Python код жишээнүүд

Бүх жишээнд `requests` сан ашигласан. Нэвтрэх token-ийг `CORGLY_TOKEN` орчны хувьсагчаас авна. Суулгах: `pip install requests`

---

## 1. POST /v1/pets/upload-photo

**Юу хийдэг вэ:** Амьтны зургийг multipart хэлбэрээр илгээж, зургийн холбоосыг буцаан авна. Таны `pet_id` бүртгэлтэй байх ёстой, зураг нь JPEG эсвэл PNG, 10 MB-аас бага байна.

```python
auth_token = os.environ["CORGLY_TOKEN"]

with open("einstein.jpg", "rb") as photo_file:
    pet_response = requests.post(
        "https://api.corg.ly/v1/pets/upload-photo",
        headers={"Authorization": f"Bearer {auth_token}"},
        data={"pet_id": "corgi_98231"},
        files={"photo": photo_file},
    )

print(pet_response.status_code)
print(pet_response.json())
```

**Хариу (200 OK), спекийн жишээ:**

```json
{
  "pet_id": "corgi_98231",
  "photo_url": "https://media.corg.ly/photos/einstein.jpg",
  "uploaded_at": "2026-10-05T12:17:00Z"
}
```

---

## 2. POST /v1/audio/translate-bark

**Юу хийдэг вэ:** Хуцах дууны аудио файлыг илгээж, амьтан юу хэлснийг монгол текстээр авна. `language=mn` нь хариуны хэл, `en` гэж өөрчилж болно.

```python
auth_token = os.environ["CORGLY_TOKEN"]

with open("einstein_bark.wav", "rb") as bark_audio_file:
    bark_response = requests.post(
        "https://api.corg.ly/v1/audio/translate-bark",
        headers={"Authorization": f"Bearer {auth_token}"},
        params={"language": "mn"},
        data={"pet_id": "corgi_98231"},
        files={"audio": bark_audio_file},
    )

print(bark_response.status_code)
print(bark_response.json()["meaning"])
```

**Хариу (200 OK), спекийн жишээ:**

```json
{
  "pet_id": "corgi_98231",
  "meaning": "Надад хоол өгөөч!",
  "confidence": 0.87
}
```

---

## 3. POST /v1/webhooks/subscribe

**Юу хийдэг вэ:** Амьтны зураг орох, хуцах дуу орчуулагдах үед таны URL руу мэдэгдэл илгээхээр бүртгэнэ. Таны URL нь интернэтээс нээлттэй (HTTPS) байх ёстой.

```python
auth_token = os.environ["CORGLY_TOKEN"]

webhook_request_body = {
    "url": "https://hooks.example.mn/corgly/events",
    "events": ["pet.photo_uploaded", "pet.bark_translated"],
}

webhook_response = requests.post(
    "https://api.corg.ly/v1/webhooks/subscribe",
    headers={"Authorization": f"Bearer {auth_token}"},
    json=webhook_request_body,
)

print(webhook_response.status_code)
print(webhook_response.json()["webhook_id"])
```

**Хариу (201 Created), спекийн жишээ:**

```json
{
  "webhook_id": "wh_5521",
  "url": "https://hooks.example.mn/corgly/events",
  "events": ["pet.photo_uploaded", "pet.bark_translated"],
  "created_at": "2026-10-05T12:20:00Z"
}
```

---

## Анхааруулга

`import os` ба `import requests` мөрүүдийг Concise зарчмын дагуу жишээнээс хассан. Ажиллуулахдаа файлынхаа эхэнд нэмнэ. Дээрх хариунууд нь `openapi.yaml` доторх жишээтэй яг ижил. `api.corg.ly` нь лабын жишээ сервер тул бодит серверээр турших боломжгүй байсан. Жинхэнэ сервертэй болмогц хариуг шалгаж, энэ файлд дахин тавина.
