# Backend of T-RAG Framework

## Description

The Backend act as the communication API between Frontend and Core, its responsiblity is to deal with all the work unrelated to ***model core*** and ***user experience / user interface*** .

## Usage

First, clone it. Remember to clone it with `--recursive` flag due to there is a submodule in this project.

> Note that if you forgot to clone itt with recursive option, you can still initial the submodules by running the following command:

```bash
git submodule update --init
```

### Project Manager

Since this project is written in `uv` format, so just make sure you have `uv` installed using:

```bash
python3 -m pip install uv
```

or whatever method or script that can achieve this.

### Dependencies

```bash
uv sync
```

And the project manager `uv` will help installing the dependencies automatically.

### Start this project

This project is written in `Flask` Framework, just start the server by running:

```bash
uv run main.py
```

> Or you can execute the activation script placed in `.venv` directory first then run `python` as usual.

> Note that don't expose this server to the public network, if you'd like to do this, you may need some ***WSGI server*** like `gunicorn`, etc.
