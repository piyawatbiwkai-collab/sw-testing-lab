# testcase
|TC-id|Path|Input|calculate|output|
|-----|----|-----|---------|------|
|TC-01|Path 1|dvds = [](0 แผ่น), isPremium = false|ไม่มีแผ่นให้บวก, ไม่มีส่วนลด|0.0|
|TC-02|Path 2|dvds = [100], (1 แผ่น), isPremium = false|100, ไม่มีส่วนลด|100|
|TC-03|Path 3|dvds[100](6 แผ่น), isPremium = false|100 * 6, 600 * 0.9|540.0|
|TC-04|Path 3|dvds[100](10 แผ่น), isPremium = false|100 * 10, (1000 * 0.9)|900.0|
|TC-05|Path 4, Path 5|dvds[100](11 แผ่น), isPremium = True|100 * 11, (1100 * 0.8), (880 * 0.9)|792.0|
|TC-06|Path 5|dvds[100](1 แผ่น), isPremium = True|100 * 0.9|90.0|
|TC-07|Path 3, Path 5|dvds[1000](9 แผ่น), isPremium = True|(1000 * 9), (9000 * 0.9), (8100 * 0.9)|7290.0|
|TC-08|Path 5|dvds[1000](100 แผ่น), isPremium = True|(1000 * 100), (100000 * 0.8), (80000 * 0.9)|72000.0|