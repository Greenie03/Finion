import ollama
import time # Ajouté pour simuler le streaming

# =====================================================================
# 1. MEMORY MANAGER (La Gestion de l'État)
# =====================================================================
# Ce composant reste le même, car sa fonction est purement logistique (gestion d'une liste)
class ConversationManager:
    """
    Gère l'historique de la conversation. Il est indépendant de tout moteur d'IA.
    """
    def __init__(self):
        # L'historique est stocké dans le format attendu par Ollama/LLMs
        self.history: list[dict[str, str]] = []
        print("✅ ConversationManager initialisé. Mémoire prête.")

    def add_message(self, role: str, content: str):
        """Ajoute un nouveau message à l'historique."""
        # Ollama utilise les rôles 'user' et 'assistant'
        self.history.append({"role": role, "content": content})

    def get_conversation_history(self) -> list[dict[str, str]]:
        """Retourne l'intégralité de l'historique pour le LLM."""
        return self.history

    def clear_history(self):
        """Réinitialise la conversation."""
        self.history = []
        print("\n--- 🗑️ Historique de la conversation effacé. Nouvelle session démarrée. ---")


# =====================================================================
# 2. LLM SERVICE (Le Moteur Ollama)
# =====================================================================
class LLMService:
    """
    Le moteur d'IA qui communique avec Ollama. Il est facilement remplaçable.
    """
    def __init__(self, model_name: str = "gemma:2b"):
        self.model_name = model_name
        print(f"⚙️ LLMService initialisé avec le modèle : {self.model_name}")

    def generate_response_stream(self, history: list[dict[str, str]], system_prompt: str):
        """
        Appelle Ollama et renvoie un générateur de chunks (stream).
        Ceci permet à l'interface d'afficher le texte au fur et à mesure.
        """
        # 1. Construction de l'historique final pour le LLM
        # On insère le prompt système comme le premier message, souvent 'system' dans l'API, 
        # mais ici nous l'ajoutons comme un message utilisateur pour la clarté dans Ollama.
        full_messages = [
            {"role": "system", "content": system_prompt} # Ollama peut parfois gérer ce rôle
        ] + history

        try:
            # 2. Appel de chat en stream
            stream = ollama.chat(
                model=self.model_name,
                messages=full_messages,
                stream=True,
            )
            return stream
        except ollama.ResponseError as e:
            print(f"\n🚨 ERREUR Ollama : Le modèle '{self.model_name}' n'est pas disponible ou le serveur Ollama est arrêté.")
            print(f"Détails : {e}")
            return None
        except Exception as e:
            print(f"\n🚨 Une autre erreur s'est produite : {e}")
            return None


# =====================================================================
# 3. TERMINAL APPLICATION (L'Interface Utilisateur)
# =====================================================================
class TerminalApp:
    """
    L'interface qui gère le flux utilisateur (input/output) via le terminal.
    Elle orchestre les autres composants.
    """
    def __init__(self, llm_service: LLMService, conversation_manager: ConversationManager):
        self.llm_service = llm_service
        self.conversation_manager = conversation_manager
        
        # Le prompt système définit la personnalité de votre Minion/Agent
        self.system_prompt = (
            "Vous êtes FINION, un assistant d'analyse financière expert et rigoureux. "
            "Votre rôle est d'aider l'utilisateur à comprendre ses finances. "
            "Vous devez être précis, analytique et toujours professionnel. "
            "Vous devez toujours répondre en français. "
            "Lorsque l'utilisateur vous parle de ses dépenses, demandez-lui de fournir des données (même si elles sont fictives pour l'instant) afin de faire une analyse pertinente."
        )

    def run(self):
        """La boucle principale de l'application."""
        print("\n" + "="*50)
        print("🚀 FINION AGENT : Assistant d'Analyse Financière (Powered by Ollama)")
        print("Type 'quitter' pour terminer la session.")
        print("="*50 + "\n")
        
        while True:
            try:
                # 1. Récupérer l'entrée utilisateur (I/O)
                user_input = input("👤 Vous > ")
                
                if user_input.lower() in ['quitter', 'exit']:
                    print("\nAu revoir! La session de FINION est terminée.")
                    break

                # 2. Ajouter l'entrée utilisateur à la mémoire
                self.conversation_manager.add_message("user", user_input)
                
                # 3. Récupérer l'historique complet
                history = self.conversation_manager.get_conversation_history()

                # 4. Générer le stream de réponse (Appel au moteur)
                response_stream = self.llm_service.generate_response_stream(
                    history=history, 
                    system_prompt=self.system_prompt
                )

                if response_stream is None:
                    # Gestion des erreurs de l'LLMService
                    input("Appuyez sur Entrée pour continuer...")
                    continue

                # 5. Affichage progressif (gestion du streaming)
                print("\n🤖 FINION > ", end="", flush=True)
                full_response = ""
                
                for chunk in response_stream:
                    content = chunk["message"]["content"]
                    print(content, end="", flush=True)
                    full_response += content
                
                print() # Nouvelle ligne après le stream
                
                # 6. Ajouter la réponse complète de l'IA à la mémoire
                self.conversation_manager.add_message("assistant", full_response)

            except KeyboardInterrupt:
                print("\n\nAu revoir! La session de FINION est terminée.")
                break


# =====================================================================
# EXÉCUTION DU PROJET
# =====================================================================
if __name__ == "__main__":
    # 1. Initialisation des composants (Découplage)

    llm_service = LLMService(model_name="gemma4:latest") 
    manager = ConversationManager()
    
    # 2. Lancement de l'interface
    app = TerminalApp(llm_service=llm_service, conversation_manager=manager)
    app.run()
