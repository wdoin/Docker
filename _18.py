import exifread


def analyze_photo(filepath):
    with open(filepath, 'rb') as f:
        tags = exifread.process_file(f)

    gps_lat = tags.get('GPS GPSLatitude')
    gps_lat_ref = tags.get('GPS GPSLatitudeRef')
    gps_lon = tags.get('GPS GPSLongitude')
    gps_lon_ref = tags.get('GPS GPSLongitudeRef')
    date = tags.get('EXIF DateTimeOriginal')
    camera = tags.get('Image Model')

    print("=== Метаданные фото ===")

    if gps_lat and gps_lon:
        lat = float(gps_lat.values[0]) + float(gps_lat.values[1]) / 60 + float(gps_lat.values[2]) / 3600
        lon = float(gps_lon.values[0]) + float(gps_lon.values[1]) / 60 + float(gps_lon.values[2]) / 3600
        if str(gps_lat_ref) == 'S':
            lat = -lat
        if str(gps_lon_ref) == 'W':
            lon = -lon
        print(f"Координаты: {lat:.6f}, {lon:.6f}")
    else:
        print("Координаты: не найдены")

    if date:
        print(f"Дата съёмки: {date}")
    else:
        print("Дата съёмки: не найдена")

    if camera:
        print(f"Устройство: {camera}")
    else:
        print("Устройство: не указано")

    print("\n=== Риски приватности ===")
    risks = []
    if gps_lat and gps_lon:
        risks.append("GPS-координаты — можно определить точное местоположение")
    if date:
        risks.append("Дата съёмки — раскрывает когда вы были в этом месте")
    if camera:
        risks.append("Модель устройства — можно отследить владельца по серии снимков")

    if risks:
        for r in risks:
            print(f"[!] {r}")
        print("\nРекомендация: удалить метаданные перед публикацией")
    else:
        print("Рисков не обнаружено")


analyze_photo("photo.jpg")