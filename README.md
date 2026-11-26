# RectangleArea ROS 2 Servisi

`alan_interfaces` özel servis arayüzü ve `alan_py` Python sunucu/istemci düğümleri.

## Kurulum ve Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
source install/setup.bash
```

## Çalıştırma Komutları

**Sunucu düğümünü başlatma:**
```bash
ros2 run alan_py sunucu
```

**İstemci düğümü ile test (Pozitif ve Negatif değer):**
```bash
ros2 run alan_py istemci 5.5 4.0
ros2 run alan_py istemci -3.0 4.0
```

**`ros2 service call` ile doğrulama:**
```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 6.0, height: 3.5}"
```

**Çıktı:**
```text
waiting for service to become available...
requester: making request: alan_interfaces.srv.RectangleArea_Request(width=6.0, height=3.5)

response:
alan_interfaces.srv.RectangleArea_Response(area=21.0, success=True)
```

## Ekran Görüntüleri

### Sunucu Çıktısı
![Sunucu Çıktısı](sunucu_ciktisi.png)

### İstemci ve Servis Çağrısı Çıktısı
![İstemci ve Servis Çıktısı](istemci_ve_servis_ciktisi.png)
