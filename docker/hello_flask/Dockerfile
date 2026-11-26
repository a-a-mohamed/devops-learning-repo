# # FROM python:3.8-slim
# # WORKDIR /app
# # COPY . .
# # RUN pip install flask mysqlclient
# # EXPOSE 5000
# # CMD ["python" , "app.py"]  

# FROM python:3.8-slim

# WORKDIR /app

# COPY . .

# RUN apt-get update && apt-get install -y \
#     gcc \
#     python3-dev \
#     libmariadb-dev \
#     pkg-config

# RUN pip install flask mysqlclient

# EXPOSE 5000

# CMD ["python", "app.py"]



## use multi stage command to reduce size of image
#problem here is all the build tools like gcc python3 dev included in final image even tho they needed only in build process

#stage 1 : Build Stage

FROM python:3.8-slim as Build

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    libmariadb-dev \
    pkg-config

RUN pip install flask mysqlclient

COPY . .

#Stage 2: Production Stage

FROM python:3.8-slim

WORKDIR /app

#It copies the /app folder (your code) from the Build stage into the final image, and leaves everything else behind.
COPY --from=Build /app /app   

EXPOSE 5000

CMD ["python" , "app.py"]



