# Student Enrollment Assistant Agent


## Setup

```bash
conda activate EDMO_L1
pip install -r requirements.txt
cp .env.example .env   # then add your GROQ_API_KEY
```

## Run using Docker:

```bash
docker build -t enrollment-agent .
docker run --rm --env-file .env enrollment-agent
```

## How to run

```bash
python -m src.main
```

## Run tests:

```bash
pytest tests/
```

