## feature_model.py 輸出結果

PS C:\Users\User\Documents\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Documents\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi-project) PS C:\Users\User\Documents\tvdi_project> & 'c:\Users\User\Documents\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Documents\tvdi_project\feature_model.py'
排除非遊戲 30 款，剩 23605 款

執行版本 A 全部 ...

### 類型的線性迴歸係數（正：遊玩時間較長）

| 類型 | 係數 |
| :--- | ---: |
| 類型_Movie | -1.787 |
| 類型_Audio Production | -0.823 |
| 類型_Software Training | -0.489 |
| 類型_Accounting | -0.282 |
| 類型_Nudity | -0.279 |
| 類型_Free To Play | -0.238 |
| 類型_Action | -0.143 |
| 類型_Violent | -0.134 |
| 類型_Massively Multiplayer | -0.125 |
| 類型_Racing | -0.112 |
| 類型_Indie | -0.095 |
| 類型_Education | -0.078 |
| 類型_Casual | -0.025 |
| 類型_Animation & Modeling | -0.000 |
| 類型_Game Development | 0.000 |
| 類型_Design & Illustration | 0.000 |
| 類型_Adventure | 0.005 |
| 類型_Simulation | 0.055 |
| 類型_Early Access | 0.132 |
| 類型_Gore | 0.149 |
| 類型_Sexual Content | 0.153 |
| 類型_Strategy | 0.170 |
| 類型_Sports | 0.177 |
| 類型_RPG | 0.185 |
| 類型_Utilities | 1.998 |

執行版本 B 排除>1000小時 ...

執行版本 C 評價>=50 ...

執行版本 D 無卡牌 ...

執行版本 E B+C ...

### === 結果對照 ===

| 版本 | 模型 | 訓練筆數 | 測試筆數 | R2_訓練 | R2_測試 | MAE_log | MAE_分鐘 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| A 全部 | 線性迴歸 | 18884 | 4721 | 0.196 | 0.199 | 0.976 | 487.894 |
| A 全部 | 隨機森林 | 18884 | 4721 | 0.636 | 0.259 | 0.910 | 470.486 |
| B 排除>1000小時 | 線性迴歸 | 18868 | 4718 | 0.201 | 0.202 | 0.973 | 375.178 |
| B 排除>1000小時 | 隨機森林 | 18868 | 4718 | 0.642 | 0.263 | 0.906 | 357.485 |
| C 評價>=50 | 線性迴歸 | 15490 | 3859 | 0.195 | 0.208 | 0.908 | 490.489 |
| C 評價>=50 | 隨機森林 | 15490 | 3859 | 0.635 | 0.272 | 0.846 | 472.801 |
| D 無卡牌 | 線性迴歸 | 18884 | 4721 | 0.165 | 0.165 | 0.999 | 488.097 |
| D 無卡牌 | 隨機森林 | 18884 | 4721 | 0.615 | 0.220 | 0.946 | 475.186 |
| E B+C | 線性迴歸 | 15478 | 3857 | 0.199 | 0.212 | 0.905 | 386.358 |
| E B+C | 隨機森林 | 15478 | 3857 | 0.640 | 0.273 | 0.845 | 368.992 |

### === 各版本前 10 重要特徵 ===

| 排名 | A 全部 | B 排除>1000小時 | C 評價>=50 | D 無卡牌 | E B+C |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | 功能_Steam Trading Cards | 功能_Steam Trading Cards | 原價 | 原價 | 原價 |
| 2 | 原價 | 原價 | 功能_Steam Trading Cards | 成就數 | 功能_Steam Trading Cards |
| 3 | 上架天數 | 上架天數 | 成就數 | 上架天數 | 上架天數 |
| 4 | 成就數 | 成就數 | 上架天數 | 功能_VR Only | 成就數 |
| 5 | 類型_Action | 類型_Action | 類型_Action | 類型_Action | 類型_Action |
| 6 | 類型_Strategy | 類型_Strategy | DLC數 | 功能_Steam Cloud | 類型_Strategy |
| 7 | 類型_Indie | DLC數 | 類型_Strategy | DLC數 | 功能_Steam Cloud |
| 8 | 功能_Steam Cloud | 類型_Indie | 語言數 | 類型_Strategy | DLC數 |
| 9 | 類型_RPG | 類型_RPG | 類型_Indie | 類型_RPG | 功能_VR Only |
| 10 | DLC數 | 功能_Steam Cloud | 功能_Steam Cloud | 語言數 | 類型_Indie |

卡牌欄位：['功能_Steam Trading Cards']
完成，檔案在 model_output_v3 資料夾