import re
import datetime

class SimpleAIChatbot:
    def __init__(self):
        self.knowledge_base = {
            'greeting': {
                'patterns': ['halo', 'hai', 'hello', 'hi', 'selamat pagi', 'selamat siang', 'selamat malam'],
                'responses': [
                    "Halo! Senang bertemu dengan Anda. Ada yang bisa saya bantu?",
                    "Hai! Saya di sini untuk membantu Anda. Apa pertanyaan Anda?",
                    "Hello! Silakan tanyakan apa yang ingin Anda ketahui."
                ]
            },
            'identity': {
                'patterns': ['siapa kamu', 'kamu siapa', 'apa nama kamu'],
                'responses': [
                    "Saya adalah AI assistant yang dibuat untuk membantu menjawab pertanyaan dengan lengkap dan informatif.",
                    "Saya adalah chatbot AI yang dirancang untuk memberikan jawaban yang komprehensif.",
                    "Saya asisten virtual AI yang siap membantu Anda dengan berbagai pertanyaan."
                ]
            },
            'weather': {
                'patterns': ['cuaca', 'weather', 'bagaimana cuaca', 'prediksi cuaca'],
                'responses': [
                    "Saya tidak memiliki akses data cuaca real-time. Namun secara umum, Anda bisa mengecek cuaca melalui:\n- BMKG untuk Indonesia\n- Weather.com untuk internasional\n- Aplikasi cuaca di smartphone Anda",
                    "Untuk informasi cuaca yang akurat, saya sarankan menggunakan layanan cuaca resmi seperti BMKG atau aplikasi cuaca terpercaya."
                ]
            },
            'time': {
                'patterns': ['jam berapa', 'waktu sekarang', 'what time'],
                'responses': [
                    f"Sekarang adalah {datetime.datetime.now().strftime('%H:%M:%S')} WIB",
                    f"Waktu saat ini: {datetime.datetime.now().strftime('%A, %d %B %Y %H:%M:%S')}"
                ]
            },
            'math': {
                'patterns': ['hitung', 'berapa', 'matematika', 'tambah', 'kurang', 'kali', 'bagi'],
                'responses': [
                    "Saya bisa membantu perhitungan matematika sederhana. Silakan tanyakan dengan format: 'hitung 2 + 2'"
                ]
            }
        }
    
    def preprocess_text(self, text):
        """Membersihkan dan memproses input teks"""
        text = text.lower().strip()
        text = re.sub(r'[^\w\s]', '', text)
        return text
    
    def calculate_math(self, text):
        """Menghitung ekspresi matematika sederhana"""
        try:
            # Hapus kata-kata non-matematika
            text = re.sub(r'[^\d\+\-\*\/\(\)\.]', '', text)
            # Evaluasi dengan aman
            result = eval(text)
            return f"Hasil perhitungan {text} = {result}"
        except:
            return None
    
    def get_response(self, user_input):
        """Mendapatkan respons untuk input pengguna"""
        processed_input = self.preprocess_text(user_input)
        
        # Cek perhitungan matematika
        math_result = self.calculate_math(user_input)
        if math_result:
            return math_result
        
        # Cari kategori yang cocok
        best_match = None
        max_matches = 0
        
        for category, data in self.knowledge_base.items():
            matches = sum(1 for pattern in data['patterns'] if pattern in processed_input)
            if matches > max_matches:
                max_matches = matches
                best_match = category
        
        if best_match:
            import random
            responses = self.knowledge_base[best_match]['responses']
            return random.choice(responses)
        else:
            return "Maaf, saya belum memahami pertanyaan Anda. Bisa Anda jelaskan lebih detail?"

# Contoh penggunaan
if __name__ == "__main__":
    chatbot = SimpleAIChatbot()
    
    print("AI Chatbot: Halo! Saya siap membantu. Ketik 'keluar' untuk berhenti.")
    
    while True:
        user_input = input("\nAnda: ")
        
        if user_input.lower() in ['keluar', 'exit', 'quit']:
            print("AI Chatbot: Terima kasih telah menggunakan layanan saya!")
            break
        
        response = chatbot.get_response(user_input)
        print(f"AI Chatbot: {response}")