import sys, time, pygame
from threading import Thread, Lock

lock = Lock()

def play_song(file_path, starting_point):
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play(start=starting_point, fade_ms=2500)

def stop_song(fade_out):
    pygame.mixer.music.fadeout(fade_out)

def animate_text(text, delay):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(1 - delay)
        print()
        
def lirik_lagu(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)
    
def animate_lyric():
    album = [
        ("\n................... .,*,*******************,,..,..", 0.999),
        (".....................,,,******************,,,,....", 0.999),
        (".....................,,*,***********/*****,,,.....", 0.999),
        ("....................#..,   .. *****//****,,,,.....", 0.999),
        (".................%/ *.,%  *.,.(, ,*******,,,,.....", 0.999),
        ("................./   %.*,***.*,# .*******,,,,.....", 0.999),
        ("...................% ,,*******.,*********,,,,.....", 0.999),
        (".................. ..%#@@@@@(*.********,*,,,......", 0.999),
        ("..                 .,&%&(,...#.*******,,,,,,......", 0.999),
        (".................. ../&..,   *.*,,,,,,,,,,,,......", 0.999),
        (".................. ,.,*&@.@*,*.*,,,,,,,,,,........", 0.999),
        (".................. ,..,,*.(*,, ,,....,..,,........", 0.999),
        ("..................       . , . ,,.................", 0.999),
        ("..................   ./. *, ..,(#.*.(.............", 0.999),
        (".................., .&@/,*. &@. ..................", 0.999),
        ("..................   @&&.(%.% ,...,...............", 0.999),
        ("..................  .%.*    ....... .,............", 0.999),
        ("..................   .*     ........ .............", 0.999),
        ("..................  ..,     ........   ...........", 0.999),
        ("..................  ..%,,.. ,........  *..........", 0.999),
    ]
    
    delay_album = [0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,]
    
    lirik = [
        ("⟦ ▶ 𝑻𝒉𝒆 𝑨𝒅𝒂𝒎𝒔 – 𝑯𝒂𝒏𝒚𝒂 𝑲𝒂𝒖 ⟧", 0.9),
        ("𝒊𝒔 𝒑𝒍𝒂𝒚𝒊𝒏𝒈… ♫", 0.95),   
        ("", 1),
        ("Tak mudah tuk bisa mencari", 0.82),
        ("rasa yang telah mati", 0.85),
        ("Namun asa telah menanti", 0.82),
        ("di dalam hati ini", 0.79),
        ("", 1),
        ("Hanya kau yang bisa", 0.85),
        ("Memastikan semua", 0.8),
        ("Segala yang ku rasa", 0.81),
        ("Hanya kau yang bisa", 0.85),
        ("Mengubah semua", 0.75),
        ("Tuk menjadi indah", 0.85),
        ("", 1),
        ("✧ ACID ✧", 0.9),
        ("WILDUT", 0.9),
        ("", 1)
    ]
    
    delay = [0.15, 0.15, 0.5, 8.1, 0.6, 0.7, 0.75, 0, 0.5, 0.8, 0.8, 0.6, 0.51, 2.5, 1, 5, 3, 5]
    
    for i in range(len(album)):
        lyric, speed = album[i]
        lirik_lagu(lyric, delay_album[i], speed)
        
    print()
    
    for i in range(1, 11):

        if i == 10:
            sys.stdout.write("\r\033[K")  
            sys.stdout.flush()
            break
        
        bar = "█████" * i
        percent = i * 10
        sys.stdout.write(f"\r{bar:<10} {percent}%")
        sys.stdout.flush()
        time.sleep(0.4) 

    for i in range(1, 9):
        if i == 8:
            sys.stdout.write("\r\033[K")  
            sys.stdout.flush()
            break
        point = "." * (i % 4)
        sys.stdout.write("\r\033[K")  
        sys.stdout.write(f"⋘ 𝑃𝑙𝑒𝑎𝑠𝑒 𝑤𝑎𝑖𝑡 – 𝑙𝑜𝑎𝑑𝑖𝑛𝑔 𝑑𝑎𝑡𝑎{point} ⋙")
        sys.stdout.flush()
        time.sleep(0.5)
         

    for i in range(len(lirik)):
        lyric, speed = lirik[i]
        lirik_lagu(lyric, delay[i], speed)
        
        # if i == 2:
        #     play_song("The Adams - Hanya Kau (Lirik).ogg", 118.5)
        
        # if i == len(lirik) - 3:
        #     stop_song(8000)
            
        
if __name__ == "__main__":
    animate_lyric()