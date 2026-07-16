from datetime import datetime
import requests
import matplotlib.pyplot as plt

def fetchRating():
    handle = input("What is your handle?")
    url = f"https://codeforces.com/api/user.rating?handle={handle}"
    try:
        rating_json = requests.get(url,timeout=10).json()
    except requests.RequestException as e:
        print(f"Error Info: {e}")
        exit()

    if (rating_json['status']=='OK'):

        dates = []
        rates = []

        for contest in rating_json["result"]:
            timestamp = contest["ratingUpdateTimeSeconds"]
            date = datetime.fromtimestamp(timestamp).date()
            rate = contest["newRating"]
            dates.append(date)
            rates.append(rate)
        return [dates,rates,handle]
    else:
        print(rating_json['comment'])
        return []

def drawPlot(list):
    if list.count !=0:
        dates = list[0]
        rates = list[1]
        handle = list[2]
        fig, ax = plt.subplots(figsize=(10,5))

        ax.plot(dates, rates,
                marker="o",
                linewidth=2)

        ax.set_xlabel("Date")
        ax.set_ylabel("Rating")
        ax.set_title(f"{handle}'s Rating History")

        ax.grid(True)

        fig.autofmt_xdate()

        plt.tight_layout()

        plt.show()


def main():
    list = fetchRating()
    drawPlot(list)


if __name__ == '__main__':
    main()
    



