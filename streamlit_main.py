import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manger, rc
import seaborn as sns
import re
import matplotlib.font_manager as fm
import streamlit as st 
import seaborn as sns
import platform 

company_name = st.text_input("회사명을 입력해 주세요", placeholder='검색할 회사명을 입력해주세요')
