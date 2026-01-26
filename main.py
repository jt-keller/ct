import geopandas as gpd


def main():
    parcels = gpd.read_file("softsites2.gpkg")
    print(parcels.columns)
    m = parcels.explore(
        column="tot_score",
        cmap="RdPu",
        scheme="NaturalBreaks",
        legend=False,
        tiles="https://tiles.jt-keller.city/naugatuck_valley/{z}/{x}/{y}",
        attr="Utile",
    )
    m.save("index.html")


if __name__ == "__main__":
    main()
