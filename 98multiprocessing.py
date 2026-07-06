import multiprocessing
import requests
import concurrent.futures


def downloadFile(url, name):
    response = requests.get(url)
    open(f"{name}.jpg", "wb").write(response.content)


url = "https://picsum.photos/2000/3000"
# pros= []
# for i in range(5):
#     # downloadFile(url, i)
#     p = multiprocessing.process(target=downloadFile, args=[url, i])
#     p.start()
#     pros.append(p)

# for p in pros:
#     p.join()

with concurrent.futures.ProcessPoolExecutor() as executor:
    l1 = [url for i in range(60)]
    l2 = [i for i in range(60)]
    results = executor.map(downloadFile, url, l)
    for r in results:
        print(r)
