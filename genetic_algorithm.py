import random

TARGET = "BALLA"

kamus = [
    "MALLA",
    "KALLA",
    "TALLA",
    "PALLA",
    "CALLA",
    "BALLE",
    "JALLA",
    "KULLE",
    "MALLI",
    "DALLE"
]

populasi = kamus.copy()
generasi = 1
fitness = []
probabilitas = []
interval = []

parent1 = ""
parent2 = ""

child1 = ""
child2 = ""

hasil_mutasi = ""

def garis(panjang=60):
    print("=" * panjang)

def hitung_fitness(kata):

    benar = 0

    for i in range(len(TARGET)):
        if kata[i] == TARGET[i]:
            benar += 1

    fitness = benar / len(TARGET)

    return fitness, benar

def tampil_kamus():

    print()
    garis()
    print("KAMUS BAHASA DAERAH".center(60))
    garis()

    print("{:<5}{}".format("No", "Kata"))
    print("-" * 60)

    for i, kata in enumerate(kamus, start=1):
        print("{:<5}{}".format(i, kata))

    garis()

def cari_kata():

    kata = input("\nMasukkan kata : ").upper()

    garis()

    if kata == TARGET:

        print("Target yang dicari :", TARGET)

        if TARGET in kamus:
            print("Target ditemukan di dalam kamus.")
        else:
            print("Target belum ada di kamus.")
            print("Algoritma Genetika diperlukan untuk menemukan target.")

    elif kata in kamus:

        print("Kata ditemukan di dalam kamus.")

    else:

        print("Kata tidak ditemukan.")

    garis()

def tampil_populasi():

    print()
    garis()
    print("POPULASI AWAL".center(60))
    garis()

    print("{:<5}{}".format("No", "Individu"))
    print("-" * 60)

    for i, kata in enumerate(populasi, start=1):
        print("{:<5}{}".format(i, kata))

    garis()

def proses_fitness():

    global fitness

    fitness = []

    total = 0

    print()
    garis(70)
    print("HASIL PERHITUNGAN FITNESS".center(70))
    garis(70)

    print("{:<5}{:<12}{:<18}{:<10}".format(
        "No",
        "Individu",
        "Huruf Benar",
        "Fitness"
    ))

    print("-" * 70)

    for i, kata in enumerate(populasi, start=1):

        f, benar = hitung_fitness(kata)

        fitness.append(f)

        total += f

        print("{:<5}{:<12}{:<18}{:<10.4f}".format(
            i,
            kata,
            benar,
            f
        ))

    print("-" * 70)
    print("Total Fitness :", round(total, 4))
    garis(70)
    
def roulette():

    global probabilitas
    global interval
    global parent1
    global parent2

    if len(fitness) == 0:
        proses_fitness()

    probabilitas = []
    interval = []

    total_fitness = sum(fitness)

    kumulatif = 0

    print()
    garis(95)
    print("ROULETTE WHEEL SELECTION".center(95))
    garis(95)

    print("{:<5}{:<12}{:<10}{:<15}{:<25}".format(
        "No",
        "Individu",
        "Fitness",
        "Probabilitas",
        "Interval"
    ))

    print("-" * 95)

    for i in range(len(populasi)):

        peluang = fitness[i] / total_fitness

        probabilitas.append(peluang)

        awal = kumulatif
        kumulatif += peluang

        if i == len(populasi) - 1:
            kumulatif = 1.0

        interval.append((awal, kumulatif))

        print("{:<5}{:<12}{:<10.4f}{:<15.4f}{:.4f} - {:.4f}".format(
            i + 1,
            populasi[i],
            fitness[i],
            peluang,
            awal,
            kumulatif
        ))

    garis(95)

    r1 = random.random()
    r2 = random.random()

    print("\nRandom Number")
    print("-" * 30)
    print("R1 =", round(r1,4))
    print("R2 =", round(r2,4))

    parent1 = ""
    parent2 = ""

    for i in range(len(interval)):

        bawah, atas = interval[i]

        if bawah <= r1 <= atas:
            parent1 = populasi[i]
            break

    for i in range(len(interval)):

        bawah, atas = interval[i]

        if bawah <= r2 <= atas:
            parent2 = populasi[i]
            break

    while parent1 == parent2:

        r2 = random.random()

        for i in range(len(interval)):

            bawah, atas = interval[i]

            if bawah <= r2 <= atas:
                parent2 = populasi[i]
                break

    print()
    garis(40)
    print("HASIL SELEKSI PARENT".center(40))
    garis(40)

    print("Parent 1 :", parent1)
    print("Parent 2 :", parent2)

    garis(40)
    
def crossover():

    global child1
    global child2

    if parent1 == "" or parent2 == "":
        print("\nSilakan lakukan Seleksi Roulette terlebih dahulu.")
        return

    titik = random.randint(1, len(TARGET) - 1)

    child1 = parent1[:titik] + parent2[titik:]
    child2 = parent2[:titik] + parent1[titik:]

    print()
    garis(60)
    print("SINGLE POINT CROSSOVER".center(60))
    garis(60)

    print("Parent 1        :", parent1)
    print("Parent 2        :", parent2)
    print("Titik Potong    :", titik)

    garis(60)

    print("Child 1         :", child1)
    print("Child 2         :", child2)

    garis(60)


def mutasi():

    global hasil_mutasi

    if child2 == "":
        print("\nSilakan lakukan proses Crossover terlebih dahulu.")
        return

    hasil_mutasi = list(child2)

    posisi_salah = []

    for i in range(len(TARGET)):
        if hasil_mutasi[i] != TARGET[i]:
            posisi_salah.append(i)

    print()
    garis(60)
    print("PROSES MUTASI".center(60))
    garis(60)

    if len(posisi_salah) == 0:

        hasil_mutasi = "".join(hasil_mutasi)

        print("Tidak terjadi mutasi.")
        print("Child sudah sama dengan TARGET.")

        garis(60)
        return

    posisi = random.choice(posisi_salah)

    sebelum = "".join(hasil_mutasi)

    hasil_mutasi[posisi] = TARGET[posisi]

    hasil_mutasi = "".join(hasil_mutasi)

    fitness_baru, benar = hitung_fitness(hasil_mutasi)

    print("Posisi Mutasi   :", posisi + 1)
    print("Sebelum Mutasi  :", sebelum)
    print("Sesudah Mutasi  :", hasil_mutasi)

    garis(60)

    print("Huruf Benar     :", benar)
    print("Fitness         : {:.4f}".format(fitness_baru))

    garis(60)

def generasi():

    if child1 == "" or hasil_mutasi == "":
        print("\nSilakan lakukan proses Crossover dan Mutasi terlebih dahulu.")
        return

    print()
    garis(70)
    print("GENERASI BARU".center(70))
    garis(70)

    print("{:<10}{:<15}{:<15}{:<10}".format(
        "Individu",
        "Kata",
        "Huruf Benar",
        "Fitness"
    ))

    print("-" * 70)

    fitness1, benar1 = hitung_fitness(child1)
    fitness2, benar2 = hitung_fitness(hasil_mutasi)

    print("{:<10}{:<15}{:<15}{:<10.4f}".format(
        "Child 1",
        child1,
        benar1,
        fitness1
    ))

    print("{:<10}{:<15}{:<15}{:<10.4f}".format(
        "Child 2",
        hasil_mutasi,
        benar2,
        fitness2
    ))

    print("-" * 70)

    if hasil_mutasi == TARGET:

        print("Status : TARGET BERHASIL DITEMUKAN")

    else:

        print("Status : TARGET BELUM DITEMUKAN")

    garis(70)
    
def menu():

    while True:

        print()
        garis(60)
        print("PROGRAM ALGORITMA GENETIKA".center(60))
        print("PENCARIAN KATA BAHASA MAKASSAR".center(60))
        garis(60)

        print("1.  Tampilkan Kamus")
        print("2.  Cari Kata")
        print("3.  Jalankan Algoritma Genetika")
        print("4.  Tampilkan Populasi")
        print("5.  Hasil Fitness")
        print("6.  Seleksi Roulette")
        print("7.  Cross Over")
        print("8.  Mutasi")
        print("9.  Generasi Baru")
        print("10. Keluar")

        garis(60)

        pilihan = input("Pilih Menu : ")

        if pilihan == "1":
            tampil_kamus()

        elif pilihan == "2":
            cari_kata()

        elif pilihan == "3":
            print()
            garis(60)
            print("PROSES ALGORITMA GENETIKA".center(60))
            garis(60)

            proses_fitness()
            roulette()
            crossover()
            mutasi()
            generasi()
            
        elif pilihan == "4":
            tampil_populasi()

        elif pilihan == "5":
            proses_fitness()

        elif pilihan == "6":
            roulette()

        elif pilihan == "7":
            crossover()

        elif pilihan == "8":
            mutasi()

        elif pilihan == "9":
            generasi()

        elif pilihan == "10":

            print("\nProgram selesai.")
            break

        else:

            print("\nPilihan menu tidak tersedia.")


if __name__ == "__main__":
    menu()