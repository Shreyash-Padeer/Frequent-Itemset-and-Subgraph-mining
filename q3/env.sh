#!/bin/bash
conda create -n JimBeamEnv python=3.10.12 -y
chmod +x gspan
source activate JimBeamEnv
conda install anaconda::numpy=1.26.4 -y
conda install anaconda::scikit-learn=1.6.1 -y
conda install anaconda::networkx=3.4.2 -y