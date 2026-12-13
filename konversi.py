import os
from moviepy.editor import AudioFileClip, VideoFileClip

def konversi_folder_ke_mp3(folder_sumber, folder_tujuan):
    if not os.path.exists(folder_tujuan):
        os.makedirs(folder_tujuan)

    for nama_file in os.listdir(folder_sumber):
        # 1. LEWATI FILE METADATA MAC/SYSTEM TERSEMBUNYI (seperti ._Adzan1.m4a)
        if nama_file.startswith('._') or nama_file.startswith('.'):
            continue
            
        path_sumber = os.path.join(folder_sumber, nama_file)
        
        if not os.path.isfile(path_sumber):
            continue
            
        nama_tanpa_ext, ekstensi = os.path.splitext(nama_file)
        ekstensi = ekstensi.lower()
        
        path_tujuan = os.path.join(folder_tujuan, f"{nama_tanpa_ext}.mp3")

        try:
            if ekstensi in ['.m4a']:
                print(f"Memproses Audio : {nama_file}...")
                audio = AudioFileClip(path_sumber)
                audio.write_audiofile(path_tujuan, logger=None)
                audio.close()
                print(f"Berhasil -> {path_tujuan}\n")

            elif ekstensi in ['.mp4', '.mpeg', '.mkv']:
                print(f"Memproses Video : {nama_file}...")
                video = VideoFileClip(path_sumber)
                audio = video.audio
                audio.write_audiofile(path_tujuan, logger=None)
                audio.close()
                video.close()
                print(f"Berhasil -> {path_tujuan}\n")

        except Exception as e:
            print(f"Gagal mengonversi {nama_file}: {e}\n")

# ==========================================
# CONTOH PENGGUNAAN:
# ==========================================
folder_asal = "bifore-bukan_knalpot" 
folder_hasil = "after-bukan_knalpot" 

print(f"Mulai konversi massal dari folder '{folder_asal}'...")
konversi_folder_ke_mp3(folder_asal, folder_hasil)
print("Selesai!")