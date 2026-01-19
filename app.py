!pip install streamlit pyngrok nltk scikit-learn pandas
import nltk
nltk.download('stopwords')
nltk.download('punkt')
!pkill streamlit
!streamlit run app.py &>/content/logs.txt &
!streamlit run app.py &>/content/logs.txt &
!pkill ngrok
!pkill streamlit
!ngrok config add-authtoken 38O6MsjY3vWEnx79FtXZ4W8a3pd_49AG775JaMHirDqBUC3L8
!streamlit run app.py &>/content/logs.txt &
from pyngrok import ngrok
print(ngrok.connect(8501))
