## clean_data1.py輸出結果
PS C:\Users\User\Documents\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Documents\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi-project) PS C:\Users\User\Documents\tvdi_project> & 'c:\Users\User\Documents\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Documents\tvdi_project\clean_data.py'
原始： (155369, 46)
重複 AppID： 0
名稱空白： 4
步驟1後： 155365
步驟2後： 155299 ，其中免費： 29991
步驟3後： 24967 ，其中免費： 2543
完成： (24967, 28) -> c:\Users\User\Documents\tvdi_project\steam_data_clean1.csv

原始資料集115369筆,46欄位 第一次過濾後為24967筆,28欄位
----------------------------------------------------------------
步驟	        剩下筆數	刪掉	            其中免費
原始            155,369		
名稱空白        155,365	    4	
只留 Windows	155,299	   66	                29,991（19.3%）
Median > 0	    24,967	   130,332（約 84%）	2,543（10.2%）

要注意第三步

刪掉 84% 不代表程式錯，但影響很大：

樣本偏向有人玩的遊戲。冷門遊戲多半沒有時數紀錄，所以結論只能推到「有遊玩時間紀錄的遊戲」，報告要寫清楚。
免費遊戲被刪得更多：免費的只留下約 8.5%，付費的留下約 18%。原因從這些數字看不出來。


## clean_data2.py輸出結果
(tvdi-project) PS C:\Users\User\Documents\tvdi_project> & 'c:\Users\User\Documents\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Documents\tvdi_project\clean_data2.py'
讀入： (24967, 28)
單人篩選後： 23635 ，其中免費： 1938
原價來源：
price_source
回推    20877
原始     2738
缺值       20
Name: count, dtype: int64
完成： (23635, 21) -> c:\Users\User\Documents\tvdi_project\steam_data_clean2.csv