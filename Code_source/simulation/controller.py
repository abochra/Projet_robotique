from time import sleep
from math import *
from simulation import *
from threading import Thread //gere les actions du robot de maniere concurrente

class Controller: 
    def __init__(self, robot): 
        