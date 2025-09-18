import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Variables
navigate_url = "http://localhost:5173"

class TestingProject(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(navigate_url)
        self.driver.implicitly_wait(30)

    def tearDown(self):
        self.driver.quit()

    def test_automate(self):
        #Click Sur le button dans la page d'acceuil
        login_button = self.driver.find_element(By.NAME,'btn')
        time.sleep(5)
        login_button.click()


        # Connexion
        Email = self.driver.find_element(By.ID,'email')
        Email.send_keys('kaw@gmail.com')

        Password= self.driver.find_element(By.ID,'password')
        Password.send_keys('098098')

        submit_button = self.driver.find_element(By.ID,'envoie')
        time.sleep(5)
        submit_button.click()


        #Create Aricle
        create_link = self.driver.find_element(By.NAME,'create')
        time.sleep(5)
        create_link.click()

        Titre = self.driver.find_element(By.ID,'titre')
        Titre.send_keys('La lampe')

        Contenu= self.driver.find_element(By.ID,'content')
        Contenu.send_keys('Bienvenue sur lorem ipsum')

        submit_button = self.driver.find_element(By.NAME,'btn-crea')
        time.sleep(5)
        submit_button.click()


        #Edit article
        submit_button = self.driver.find_element(By.NAME,'edit-1')
        time.sleep(5)
        submit_button.click()

        Titre = self.driver.find_element(By.ID,'titre')
        Titre.send_keys('La lampe')

        Contenu= self.driver.find_element(By.ID,'content')
        Contenu.send_keys('Bienvenue sur lorem ipsum')

        submit_button = self.driver.find_element(By.NAME,'edit-2')
        time.sleep(5)
        submit_button.click()


        # Cliquer sur le bouton qui déclenche la boîte de dialogue
        submit_button = self.driver.find_element(By.XPATH, "//button[@name='delete-1']") 
        time.sleep(5)
        submit_button.click()   

        # Attendre que la boîte de dialogue apparaisse
        try:
            ok_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//button[text()="OK"]'))
            )
            # Pour confirmer la suppression
            ok_button.click()
            print("Article supprimé.")

        except Exception as e:
            print("Erreur : ", e)

        # Si vous souhaitez annuler la suppression
        # Commentaire la partie précédente et décommenter la suivante
        # try:
        #     cancel_button = WebDriverWait(driver, 10).until(
        #         EC.element_to_be_clickable((By.XPATH, '//button[text()="Annuler"]'))
        #     )
        #     cancel_button.click()
        #     print("Suppression annulée.")

        # except Exception as e:
        #     print("Erreur : ", e)



        #Navigation du menu
        acceuil_link = self.driver.find_element(By.NAME,'acceuil')
        time.sleep(5)
        acceuil_link.click()

        list_link = self.driver.find_element(By.NAME,'list')
        time.sleep(5)
        list_link.click()

        profil_link = self.driver.find_element(By.NAME,'profil')
        time.sleep(5)
        profil_link.click()

        submit_button = self.driver.find_element(By.NAME,'retun-login')
        time.sleep(5)
        submit_button.click()


        #Retouner pour connecter à nouveaux
        Email = self.driver.find_element(By.ID,'email')
        Email.send_keys('kaw@gmail.com')

        Password= self.driver.find_element(By.ID,'password')
        Password.send_keys('098098')

        submit_button = self.driver.find_element(By.ID,'envoie')
        time.sleep(5)
        submit_button.click()


        # time.sleep(10)


if __name__=='__main__':
    unittest.main()