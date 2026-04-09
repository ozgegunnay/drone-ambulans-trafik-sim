# Drone Destekli Ambulans Trafik Temizleme Sistemi
### Drone-Assisted Ambulance Traffic Clearance System

> TUBITAK 2209-A Universite Ogrencileri Arastirma Projeleri Destekleme Programi

## Proje Hakkinda

Kentsel ortamlarda ambulanslarin trafik icinde ilerlemesi zaman kaybina yol acmaktadir. Bu proje ambulansin onunde ozerk bir drone gondererek araclara sinyal iletilmesini ve serit bosaltilmasini simule etmektedir.

In urban environments ambulances lose critical time due to congested traffic. This project simulates an autonomous drone sent ahead of the ambulance to signal vehicles and clear the lane.

## Simulasyon Ozellikleri

- 5 seritli yol ortami
- Drone ambulanstan 110px onde ilerler
- Akilli serit bosaltma: drone yaklastiginda araclar farkli seride gecer
- Coklu arac turleri: otomobil, otobus, kamyon, motorsiklet
- main.py: OOP tabanli ana simulasyon
- try.py: liste tabanli prototip surum

## Gorsel Dosyalar Hakkinda / About Image Assets

> Bu repoda arac gorselleri (PNG ikonlar) bulunmamaktadir.
> Simulasyonu calistirmak icin asagidaki PNG dosyalarini kendiniz temin edip
> proje klasorune eklemeniz gerekmektedir:
>
> ambulance2.png, drone3.png, car2.png, car3.png, car8.png,
> bus.png, truck.png, truck3.png, motor.png, motor2.png
>
> ---
> Image assets (PNG icons) are not included in this repository.
> To run the simulation, please provide your own PNG files with the above names
> and place them in the project folder.

## Kurulum

pip install -r requirements.txt
python main.py

## Gelistirici

Ozge Gunay - TUBITAK 2209-A
