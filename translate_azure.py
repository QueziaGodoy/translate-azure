import requests
from bs4 import BeautifulSoup
from langchain_openai.chat_models.azure import AzureChatOpenAI

def extract_text_from_url(url):
    response = requests.get(url)

    if response.status_code == 200:
      soup = BeautifulSoup(response.text, 'html.parser')

      for script_or_style in soup(['script', 'style']):
        script_or_style.decompose()
      texto = soup.get_text(separator=' ')

        #limpar texto

      linhas = (line.strip() for line in texto.splitlines())
      parts = (phrase.strip() for line in linhas for phrase in line.split("  "))
      texto_limpo = '\n'.join(part for part in parts if part)
      return texto_limpo

    else:
        print(f"Failed to retrieve the webpage. Status code: {response.status_code}")
        return None


    text = soup.get_text()
    return text

extract_text_from_url('https://dev.to/kenakamu/azure-open-ai-in-vnet-3alo')



client = AzureChatOpenAI(
    azure_endpoint="",
    api_version="",
    deployment_name="",
    max_retries=0
)

def translate_article(text, lang):
  message = [
      ("system" , "Você atua como tradutor de textos"),
      ("user", f"Traduza o {text} para o idioma {lang} e responda em markdown")
  ]

  response = cliente.invoke(messages)
  print(response.content)
  return response.content

  translate_article("Even though the models themselves are the same, there are many differences including:", "portuges")


url = "https://dev.to/kenakamu/azure-open-ai-in-vnet-3alo"
text = extract_text_from_url(url)
article = translate_article(text, "português")

print(article)