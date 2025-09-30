# hello-python

Tiny Python CLI with three commands: `greet`, `add`, and `time`.

## Run locally
```bash
# greet
python app.py greet Bunny

# add
python app.py add 2 3

# time
python app.py time
```

## Run with Docker
```bash
docker build -t hello-python .
docker run --rm hello-python python app.py greet Bunny
docker run --rm hello-python python app.py add 2 3
docker run --rm hello-python python app.py time
```
