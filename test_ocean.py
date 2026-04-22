import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

def main():
    # Создаем холст с проекцией Меркатора (стандарт для навигации)
    fig = plt.figure(figsize=(10, 7))
    ax = plt.axes(projection=ccrs.Mercator())

    # Устанавливаем границы: Атлантика (от Америки до Европы/Африки)
    # Координаты: [запад, восток, юг, север]
    ax.set_extent([-80, 10, -20, 60], crs=ccrs.PlateCarree())

    # Добавляем детали карты
    ax.add_feature(cfeature.LAND, facecolor='lightgray')
    ax.add_feature(cfeature.COASTLINE)
    ax.add_feature(cfeature.OCEAN, facecolor='azure')
    ax.add_feature(cfeature.BORDERS, linestyle=':')

    # Рисуем сетку координат
    ax.gridlines(draw_labels=True, dms=True, x_inline=False, y_inline=False)

    plt.title("Базовая карта Атлантики\n(Среда настроена верно!)", fontsize=15)
    plt.show()

if __name__ == "__main__":
    main()