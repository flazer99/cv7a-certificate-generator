# Certificate Generator

## Setup

```bash
pip install -r requirements.txt
```

Provide your own assets (they are git-ignored):

| What | Default path | Configure via |
|------|--------------|---------------|
| Participant CSV | `data/<EVENT>_participants.csv` | `CERT_DATA_PATH` env var |
| Certificate templates | `certTemplates/<EVENT>_Participation.jpg`, `certTemplates/<EVENT>_Exceptional.jpg` | `TEMPLATES` in `certificateGenerator.py` |
| Font | `fonts/<YOUR_FONT>.ttf` | `CERT_FONT_PATH` env var |

The CSV needs an `Email` column followed by a certificate-type column:

```csv
Email,Type
jane@example.com,1
john@example.com,3
```

Type `3` gets the "exceptional" template; everything else gets "participation". Change the mapping, text colour, font size and name position at the top of `certificateGenerator.py` to fit your template.

## Run

```bash
uvicorn server:app --reload
```

```bash
curl -X POST http://localhost:8000/requestCertificate \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe", "email": "jane@example.com"}' \
  -o certificate.jpeg
```

Set `ALLOWED_ORIGINS` (comma-separated) to your frontend's URL in production.
