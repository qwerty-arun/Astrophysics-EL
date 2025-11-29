import lightkurve as lk

def main():
    # Search for Kepler observations of Kepler-69
    search_result = lk.search_lightcurve('Kepler-69', author='Kepler', cadence='long')
    # Download all available Kepler light curves
    lc_collection = search_result.download_all()
    lc_collection.plot();



if __name__ == "__main__":
    main()
