import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "http://localhost:5173"

@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(7) 
    yield driver
    driver.quit()


def preencher(driver, nome_atributo, valor):
        campo = driver.find_element(By.NAME, nome_atributo)
        campo.clear()
        campo.send_keys(valor)

def clicar_cadastrar(driver):
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

def verificar_erro_na_tela(driver, texto_erro):
    return texto_erro in driver.page_source



def test_0_senha_curta(driver):
    driver.get(BASE_URL)
    preencher(driver, "nome", "Lionel Messi")
    preencher(driver, "email", "messi@teste.com")
    preencher(driver, "confirmarEmail", "messi@teste.com")
    preencher(driver, "senha", "123") 
    preencher(driver, "confirmarSenha", "123")
    clicar_cadastrar(driver)
    time.sleep(7)
    
    
    assert verificar_erro_na_tela(driver, "Mínimo 6 caracteres")

def test_1_telefone_invalido(driver):
    driver.get(BASE_URL)
    preencher(driver, "telefone", "751234") 
    clicar_cadastrar(driver)
    time.sleep(7)
    
    assert verificar_erro_na_tela(driver, "Mínimo 12 caracteres")

def test_2_cpf_invalido(driver):
    driver.get(BASE_URL)
    preencher(driver, "cpf", "111.222.333") 
    clicar_cadastrar(driver)
    time.sleep(7)
    
    assert verificar_erro_na_tela(driver, "Mínimo 11 caracteres")

def test_3_email_invalido(driver):
    driver.get(BASE_URL)
    preencher(driver, "email", "messi@com") 
    clicar_cadastrar(driver)
    time.sleep(7)
    
    assert verificar_erro_na_tela(driver, "Email inválido")

def test_4_divergencia_campos(driver):
    
    driver.get(BASE_URL)
    preencher(driver, "email", "messi@teste.com")
    preencher(driver, "confirmarEmail", "ronaldo@teste.com")
    preencher(driver, "senha", "123456")
    preencher(driver, "confirmarSenha", "654321")
    clicar_cadastrar(driver)
    time.sleep(7)
    
    assert verificar_erro_na_tela(driver, "Emails não coincidem")
    assert verificar_erro_na_tela(driver, "Senhas não coincidem")

def test_5_sucesso(driver):
    driver.get(BASE_URL)
    preencher(driver, "nome", "Lionel Messi")
    preencher(driver, "telefone", "75912345678")     
    preencher(driver, "cpf", "12345678909")      
    preencher(driver, "email", "messi@teste.com")
    preencher(driver, "confirmarEmail", "messi@teste.com")
    preencher(driver, "senha", "123456")
    preencher(driver, "confirmarSenha", "123456")

    clicar_cadastrar(driver)
    time.sleep(7) 
    
    
    assert verificar_erro_na_tela(driver, "Morador cadastrado com sucesso!")