###############################################
# BASE IMAGE
###############################################
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV QT_QPA_PLATFORM=offscreen
###############################################
# SYSTEM DEPENDENCIES
###############################################
RUN apt-get update && apt-get install -y \
    git \
    python3 \
    python3-pip \
    python3-setuptools \
    python-is-python3 \
    unzip \
    libglib2.0-0 \
    libx11-6 \
    libxcb1 \
    libxext6 \
    libxrender1 \
    libsm6 \
    libice6 \
    && rm -rf /var/lib/apt/lists/*

# Additional System Dependencies for PyQt6 and Graphics
RUN apt-get update && apt-get install -y libgl1
RUN apt-get update && apt-get install -y libxkbcommon-x11-0
RUN apt-get update && apt-get install -y libdbus-1-3
RUN apt-get update && apt-get install -y libegl1
RUN apt-get update && apt-get install -y libfontconfig1

# Additional Python Dependencies
RUN pip3 install PyQt6
RUN pip3 install matplotlib
RUN pip3 install networkx
RUN pip3 install scikit-learn
RUN pip3 install numpy
RUN pip3 install pymupdf
RUN pip3 install pytest



###############################################
# WORKING DIRECTORY + GIT SETUP
###############################################
WORKDIR /app

RUN git init \
    && git config --global user.email "agent@example.com" \
    && git config --global user.name "Agent" \
    && echo "# Workspace" > README.md \
    && git add README.md \
    && git commit -m "Initial commit"

###############################################
# EVALUATION ASSETS DIRECTORY
###############################################
# Populated at RUNTIME by the evaluation script.
RUN mkdir -p /eval_assets

CMD ["/bin/bash"]