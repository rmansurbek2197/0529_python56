class RuleBasedChatbot:
    def __init__(self):
        self.rules = {
            'salom': 'Salom, qanday yordam kerak?',
            'hayr': 'Xayr, sizda nima bor edi?',
            'yordam': 'Sizga qanday yordam kerak?',
            'default': 'Sizning so\'zingizni tushunmadim'
        }

    def get_response(self, message):
        for key in self.rules:
            if key in message.lower():
                return self.rules[key]
        return self.rules['default']

    def start(self):
        print('Chatbot ishga tushdi')
        while True:
            message = input('Siz: ')
            if message.lower() == 'quit':
                break
            print('Chatbot:', self.get_response(message))

class AdvancedChatbot(RuleBasedChatbot):
    def __init__(self):
        super().__init__()
        self.advanced_rules = {
            'ma\'lumot': 'Sizga qanday ma\'lumot kerak?',
            'yordam kerak': 'Sizga qanday yordam kerak?'
        }

    def get_response(self, message):
        for key in self.advanced_rules:
            if key in message.lower():
                return self.advanced_rules[key]
        return super().get_response(message)

class ExpertChatbot(AdvancedChatbot):
    def __init__(self):
        super().__init__()
        self.expert_rules = {
            'qanday qilib': 'Sizga qanday qilib yordam kerak?',
            'nima uchun': 'Sizga nima uchun yordam kerak?'
        }

    def get_response(self, message):
        for key in self.expert_rules:
            if key in message.lower():
                return self.expert_rules[key]
        return super().get_response(message)

def main():
    chatbot = ExpertChatbot()
    chatbot.start()

main()