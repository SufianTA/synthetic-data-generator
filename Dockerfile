FROM python:3.12-alpine
WORKDIR /app
COPY paired_noise.py ./
USER 65534:65534
ENTRYPOINT ["python", "-I", "-B", "paired_noise.py"]
CMD ["--example"]
