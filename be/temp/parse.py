import json

json_path = "/Users/q/Desktop/McGill Archive/F25/db-h/project/be/temp/data.json"

# load the json file
with open(json_path, 'r') as f:
    data = json.load(f)

# extract only name, lon, and lat from each station
filtered_stations = []
for station in data['data']['stations']:
    print(station['name'])
#     filtered_station = {
#         'name': station.get('name'),
#         'lon': station.get('lon'),
#         'lat': station.get('lat')
#     }
#     filtered_stations.append(filtered_station)

# # print the filtered data
# print(f"Total stations: {len(filtered_stations)}")
# print("\nFirst 5 stations:")
# for i, station in enumerate(filtered_stations[:5], 1):
#     print(f"{i}. {station['name']} - Lat: {station['lat']}, Lon: {station['lon']}")

# # save filtered data to a new file
# output_path = "/Users/q/Desktop/McGill Archive/F25/db-h/project/be/temp/filtered_data.json"
# with open(output_path, 'w', encoding='utf-8') as f:
#     json.dump(filtered_stations, f, indent=2, ensure_ascii=False)

# print(f"\nFiltered data saved to: {output_path}")