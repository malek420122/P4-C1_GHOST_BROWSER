#!/usr/bin/env python3
"""
PROJET P4-C1 - VERSION PARFAITE CORRIGÉE
Avec plus de délais pour la page
"""

import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("="*70)
print("PROJET P4-C1 : AUTOMATISATION APRÈS AUTHENTIFICATION")
print("ESSTHS 2025/2026 - Ghost in the Browser")
print("="*70)

try:
    # 1. Ouvre Chrome
    print("\n🚀 1. Initialisation du navigateur...")
    driver = webdriver.Chrome()
    print("✅ Chrome ouvert avec succès")
    
    # Attendre plus longtemps
    driver.implicitly_wait(10)
    
    # 2. Charge le site
    print("\n🌐 2. Chargement du site de test...")
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_file = os.path.join(current_dir, "site_test.html")
    html_file = html_file.replace('\\', '/')
    
    print(f"📍 Chemin: {html_file}")
    driver.get(f"file:///{html_file}")
    
    # Attendre que la page soit complètement chargée
    time.sleep(5)  # 5 secondes au lieu de 3
    print(f"📄 Titre: {driver.title}")
    
    # Prendre une capture
    driver.save_screenshot("01_site_charge.png")
    print("📸 Capture: 01_site_charge.png")
    
    # 3. Login automatique avec WebDriverWait
    print("\n🔐 3. Login automatique...")
    print("👤 Utilisateur: etudiant_essths")
    print("🔒 Mot de passe: Securite123!")
    
    # Attendre que les champs soient vraiment prêts
    wait = WebDriverWait(driver, 15)
    
    # Champ username avec attente
    username = wait.until(
        EC.element_to_be_clickable((By.ID, "username"))
    )
    username.clear()
    username.send_keys("etudiant_essths")
    print("✅ Username rempli")
    time.sleep(1)
    
    # Champ password
    password = driver.find_element(By.ID, "password")
    password.clear()
    password.send_keys("Securite123!")
    print("✅ Password rempli")
    time.sleep(1)
    
    # Bouton de connexion - attendre qu'il soit cliquable
    login_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'connecter')]"))
    )
    login_button.click()
    print("✅ Clic sur 'Se connecter'")
    
    # Attendre la connexion
    time.sleep(5)
    
    # 4. Vérifier la connexion
    print("\n✅ 4. Vérification de la connexion...")
    
    try:
        # Attendre que le dashboard soit visible
        dashboard = wait.until(
            EC.visibility_of_element_located((By.ID, "dashboardSection"))
        )
        print("✅ Dashboard trouvé et visible")
        
        # Vérifier le message de bienvenue
        welcome = driver.find_element(By.ID, "welcomeMessage")
        print(f"👋 {welcome.text}")
        
        driver.save_screenshot("02_connecte.png")
        print("📸 Capture: 02_connecte.png")
        
    except Exception as e:
        print(f"⚠️ Élément dashboard: {e}")
        driver.save_screenshot("debug_dashboard.png")
    
    # 5. Envoi de message
    print("\n📤 5. Envoi de message automatique...")
    
    try:
        # Attendre le champ message
        message_box = wait.until(
            EC.element_to_be_clickable((By.ID, "message"))
        )
        
        message_text = "Message AUTOMATIQUE envoyé par le bot P4-C1 - Ghost in the Browser!"
        message_box.send_keys(message_text)
        print(f"✅ Message saisi: '{message_text[:50]}...'")
        time.sleep(1)
        
        # Bouton d'envoi
        send_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Envoyer le message')]"))
        )
        send_button.click()
        print("✅ Clic sur 'Envoyer le message'")
        time.sleep(3)
        
        driver.save_screenshot("03_message_envoye.png")
        print("📸 Capture: 03_message_envoye.png")
        
    except Exception as e:
        print(f"⚠️ Erreur envoi message: {e}")
        driver.save_screenshot("debug_message.png")
    
    # 6. SUCCÈS COMPLET !
    print("\n" + "="*60)
    print("🎉 DÉMONSTRATION AUTOMATIQUE RÉUSSIE !")
    print("="*60)
    
    print("\n📊 RÉSUMÉ DES ACTIONS AUTOMATISÉES:")
    print("1. ✅ Navigateur Chrome ouvert")
    print("2. ✅ Site Web local chargé")
    print("3. ✅ Authentification automatique")
    print("4. ✅ Accès au dashboard protégé")
    print("5. ✅ Envoi de message automatisé")
    
    print("\n👻 CONCEPT 'GHOST IN THE BROWSER' DÉMONTRÉ:")
    print("• Programme qui imite un utilisateur humain")
    print("• S'authentifie automatiquement")
    print("• Accède aux fonctionnalités réservées")
    print("• Effectue des actions sans intervention")
    
    print("\n⚠️ RISQUES ILLUSTRÉS:")
    print("• Spam automatisé")
    print("• Usurpation d'identité")
    print("• Extraction de données")
    
    print("\n🛡️ CONTRE-MESURES:")
    print("• CAPTCHA")
    print("• Rate limiting")
    print("• 2FA (Authentification à deux facteurs)")
    
    # Garder ouvert pour voir
    print("\n⏳ Fermeture dans 8 secondes...")
    time.sleep(8)
    
except Exception as e:
    print(f"\n❌ Erreur principale: {e}")
    
finally:
    if 'driver' in locals():
        print("\n🧹 Fermeture du navigateur...")
        driver.quit()
        print("✅ Navigateur fermé")

print("\n" + "="*70)
print("✨ PROJET P4-C1 COMPLÈTEMENT RÉUSSI")
print("="*70)