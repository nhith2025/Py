import sys
import time
import math
from colorama import init, Fore, Style

init(autoreset=True)

def get_wave_color(pos, t):
    frequency = 0.4
    speed = 10
    
    r = int(127 + 127 * math.sin(frequency * pos + speed * t + 0))
    g = int(127 + 127 * math.sin(frequency * pos + speed * t + 2))
    b = int(127 + 127 * math.sin(frequency * pos + speed * t + 4))
    
    return f"\033[38;2;{r};{g};{b}m"

def creative_karaoke(text, duration):
    if text == "</>":
        print(Fore.YELLOW + Style.BRIGHT + " " * 10 + text)
        time.sleep(duration)
        return

    start_time = time.time()
    
    while True:
        elapsed = time.time() - start_time
        if elapsed >= duration:
            break
            
        progress = elapsed / duration
        current_char_idx = int(progress * len(text))
        
        line_output = ""
        for i in range(len(text)):
            if i < current_char_idx:
                color = get_wave_color(i, time.time())
                line_output += color + Style.BRIGHT + text[i]
            elif i == current_char_idx:
                line_output += Fore.WHITE + Style.BRIGHT + text[i]
            else:
                line_output += "\033[90m" + text[i]

        sys.stdout.write("\r" + "    " + line_output)
        sys.stdout.flush()
        
        time.sleep(1/60)

    sys.stdout.write("\r" + "    " + Fore.CYAN + Style.BRIGHT + text + " " * 5 + "\n")

def main():
    lyrics = [
        ("Cô ấy tốt hơn em, mà cô ta cũng thương anh mà", 4.5),
        ("Bao lâu dựng xây nay phải thua một người thứ ba", 4.2),
        ("Cô ấy như em vậy, hy sinh cho anh tất cả", 4.0),
        ("Rồi bị bỏ rơi giống như một nhành hoa", 3.8),
        ("</>", 0.5),
        ("Cô ấy cướp anh đi, rồi em đâu nói không nên lời", 4.2),
        ("Người thay thế để lại em một bầu trời bối rối", 4.5),
        ("Chẳng có cơ hội, bận tâm một kẻ tồi", 3.5),
        ("Là tại sao em làm gì có lỗi...", 4.0),
        ("</>", 1.0),
        ("Em thấy anh bên cô ta", 2.5),
        ("Rồi bỏ mặc em cùng những xót xa", 3.0),
        ("Cô ấy có hoa, có quà", 2.8),
        ("Trên lối anh về có cô đơn không?", 3.5)
    ]

    width = 50
    
    time.sleep(1)

    for line, duration in lyrics:
        creative_karaoke(line, duration)

    print("\n" + Fore.GREEN + Style.BRIGHT)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n" + Fore.RED)