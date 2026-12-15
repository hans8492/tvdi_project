## eda.part1-3.py 輸出結果
PS C:\Users\User\Desktop\tvdi專題\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Desktop\tvdi專題\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi_project) PS C:\Users\User\Desktop\tvdi專題\tvdi_project> & 'c:\Users\User\Desktop\tvdi專題\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Desktop\tvdi專題\tvdi_project\eda_data1.py'

==================== 1. 總覽 ====================
列數：23635　欄數：21
                               型態   缺值數   缺值%
AppID                       int64     0  0.00
Name                          str     0  0.00
Release date                  str     0  0.00
Estimated owners              str     0  0.00
Peak CCU                    int64     0  0.00
Price                     float64     0  0.00
Discount                  float64     6  0.03
DLC count                   int64     0  0.00
Supported languages           str     0  0.00
Full audio languages          str     0  0.00
Positive                    int64     0  0.00
Negative                    int64     0  0.00
Achievements                int64     0  0.00
Recommendations             int64     0  0.00
Average playtime forever    int64     0  0.00
Median playtime forever     int64     0  0.00
Categories                    str     0  0.00
Genres                        str    60  0.25
Tags                          str  2044  8.65
Initial price             float64     0  0.00
price_source                  str     0  0.00
重複 AppID 筆數： 0

==================== 2. 目標分布（分鐘） ====================
count      23635.00
mean         795.67
std        25399.99
min            1.00
1%             1.00
5%             9.00
25%           82.00
50%          206.00
75%          385.00
95%         1457.60
99%         5373.48
max      3429544.00
偏度（原始）： 117.39
偏度（log1p）： -0.39

==================== 3. 數值欄位 ====================
無法解析的發售日期筆數： 0
                       count     mean      std  min     1%     5%      25%      50%     75%      95%      99%      max
initial_price        23635.0    11.99    11.89  0.0    0.0    0.0     3.99     9.95    16.8    34.95    59.97    299.9
achievements         23635.0    43.02   261.90  0.0    0.0    0.0     0.00    19.00    37.0    86.00   228.32   9821.0
dlc_count            23635.0     1.56    26.56  0.0    0.0    0.0     0.00     0.00     1.0     5.00    20.00   3703.0
num_languages        23635.0     6.19     8.80  0.0    1.0    1.0     1.00     4.00     9.0    16.00    29.00    103.0
num_audio_languages  23635.0     1.78     6.91  0.0    0.0    0.0     0.00     1.00     2.0     6.00    16.00    103.0
days_since_release   23635.0  2758.27  1502.25  4.0  368.0  539.7  1460.00  2873.00  3804.0  5165.00  6675.00  10759.0

--- initial_price：最大 10 筆 ---
  AppID                                Name  initial_price
 253670               Aartform Curvy 3D 3.0         299.90
 999660   SAMURAI SHODOWN NEOGEO COLLECTION         266.60
 860670 ❂ Hexaluga ❂ Dungeons and Hunting ☠         199.99
 865940     SNK 40th ANNIVERSARY COLLECTION         199.93
1526600                             MaJiang         160.00
 248170                Clickteam Fusion 2.5          99.99
2394350 aerofly RC 10 - RC Flight Simulator          99.99
1774380                       Cine Tracer 2          89.99
1076160          Command: Modern Operations          79.99
1775550    Gary Grigsby's War in the East 2          79.98
--- initial_price：最小 10 筆 ---
  AppID                               Name  initial_price
 334030                         Epic Arena            0.0
 671700               Dead Horizon: Origin            0.0
 514970                    Drive Megapolis            0.0
3174070      Texas Hold'em Poker: Pokerist            0.0
 478980                Mansions of Madness            0.0
 316030         Disney Alice in Wonderland            0.0
 404480   SC2VN - The eSports Visual Novel            0.0
3105890                             PIONER            0.0
 783050 Bear With Me - Collector's Edition            0.0
1290260     Dark Roll: Free Kick Challenge            0.0

--- achievements：最大 10 筆 ---
 AppID                                        Name  achievements
573060                                  LOGistICAL          9821
640310                               Drive-By Hero          5394
444930                            Zaccaria Pinball          5000
585830                             Ninja Stealth 2          5000
850050                      Achievement Idler: Red          5000
693250                                   Panda Run          5000
655100                                       Oik 3          5000
658430 Professor Watts Word Search: Into The Ocean          5000
687490           Trivia Vault: Super Heroes Trivia          5000
712010                        Chevo Lurker: Exodus          5000
--- achievements：最小 10 筆 ---
  AppID                             Name  achievements
 375510            New kind of adventure             0
 558660               it's always monday             0
 716870                     Gravity Ball             0
2725090     HER TREES : THE PUZZLE HOUSE             0
 306200              The Happy Hereafter             0
2287970                 Dungeon's Legion             0
2094070                     Quest Master             0
 434920                    Last Heroes 2             0
 850500          Slum Ball VR Tournament             0
 260730 Desperados: Wanted Dead or Alive             0

--- dlc_count：最大 10 筆 ---
  AppID                                            Name  dlc_count
1196310                             Fantasy Grounds VTT       3703
 221680 Rocksmith® 2014 Edition REMASTERED LEARN & PLAY        967
  24010                         Train Simulator Classic        782
 838380                                 DEAD OR ALIVE 6        461
1784570                  Trainz Railroad Simulator 2022        316
1333350                                    Angel Legion        314
 553520                  Trainz Railroad Simulator 2019        272
 620980                                      Beat Saber        261
1446780                             MONSTER HUNTER RISE        252
 314160     Microsoft Flight Simulator X: Steam Edition        234
--- dlc_count：最小 10 筆 ---
  AppID                         Name  dlc_count
 375510        New kind of adventure          0
 914710                 Cat Quest II          0
1527880        Darkness Under My Bed          0
 558660           it's always monday          0
1712890            Desolation Tycoon          0
 716870                 Gravity Ball          0
1477330               Soulestination          0
2725090 HER TREES : THE PUZZLE HOUSE          0
 306200          The Happy Hereafter          0
2287970             Dungeon's Legion          0

--- num_languages：最大 10 筆 ---
  AppID                         Name  num_languages
2725090 HER TREES : THE PUZZLE HOUSE            103
 692200             aMAZE Dark Times            103
2193650                   SEX HELL 👹            103
 593640                     Papetura            103
 673800                      Zup! XS            103
1836120                  QUICKERFLAK            103
3399950                  Your Mother            103
 898450           UBERMOSH:SANTICIDE            103
1181000               UBERMOSH:OMEGA            103
 658550                  Zup! Zero 2            103
--- num_languages：最小 10 筆 ---
  AppID                    Name  num_languages
 654970            Numberline 2              0
 375510   New kind of adventure              1
 558660      it's always monday              1
1712890       Desolation Tycoon              1
 716870            Gravity Ball              1
 485430            NAL Is Alive              1
2094070            Quest Master              1
 434920           Last Heroes 2              1
 850500 Slum Ball VR Tournament              1
 764470               Gear Path              1

--- num_audio_languages：最大 10 筆 ---
  AppID               Name  num_audio_languages
 692200   aMAZE Dark Times                  103
 593640           Papetura                  103
 673800            Zup! XS                  103
1836120        QUICKERFLAK                  103
 898450 UBERMOSH:SANTICIDE                  103
1181000     UBERMOSH:OMEGA                  103
 658550        Zup! Zero 2                  103
 640380     UBERMOSH Vol.5                  103
 864300              qop 3                  103
1026820      Coloring Game                  103
--- num_audio_languages：最小 10 筆 ---
  AppID                                  Name  num_audio_languages
1025440                    Fantasy General II                    0
 688420             Bad North: Jotunn Edition                    0
 334030                            Epic Arena                    0
1110050                        Evan's Remains                    0
 375510                 New kind of adventure                    0
3371770                         Funguys Swarm                    0
1555110 Chasing Tails ~A Promise in the Snow~                    0
 914710                          Cat Quest II                    0
1712890                     Desolation Tycoon                    0
1477330                        Soulestination                    0

--- days_since_release：最大 10 筆 ---
 AppID                      Name  days_since_release
282010      Carmageddon Max Pack               10759
232770                    POSTAL               10622
    70                 Half-Life               10252
    50 Half-Life: Opposing Force                9905
 65540                  Gothic 1                9405
   130     Half-Life: Blue Shift                9327
200960               Geneforge 1                9144
 40990                     Mafia                8874
200980               Geneforge 2                8567
259340        Chicken Shoot Gold                8444
--- days_since_release：最小 10 筆 ---
  AppID                                        Name  days_since_release
4738100                           10 Million Pixels                   4
3384600 Professor Layton and the New World of Steam                   5
2916700                Attack on Titan 3 / A.O.T. 3                   5
4150720                      Drunken Goddess Reflux                   6
5138990                                   Unharvest                   7
5376840      Alt Video - Personal Retro Video Store                   7
4207470                                 Void Sirens                   9
2272360            Warhammer 40,000: Dawn of War IV                  11
3890260                                   Edenwound                  13
3098070                       Cinema Simulator 2027                  14

==================== 缺原價的遊戲 ====================
Empty DataFrame
Columns: [AppID, Name, Price, Discount, Initial price, price_source]
Index: []

完成，圖表在：C:\Users\User\Desktop\tvdi專題\tvdi_project\eda_output

## eda.part4.py 輸出結果
PS C:\Users\User\Documents\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Documents\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi-project) PS C:\Users\User\Documents\tvdi_project> & 'c:\Users\User\Documents\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Documents\tvdi_project\eda_part4.py'

===== 免費（原價 = 0） =====（時數單位：分鐘）
     games   q25  median    q75   pct
No   21698  91.0   214.0  398.0  91.8
Yes   1937  33.0    87.0  238.0   8.2

===== 有交換卡牌 =====（時數單位：分鐘）
     games    q25  median    q75   pct
No   14363   46.0   150.0  397.0  60.8
Yes   9272  161.0   242.0  374.0  39.2

===== 有多人模式 =====（時數單位：分鐘）
     games   q25  median    q75   pct
No   17973  79.0   204.0  370.0  76.0
Yes   5662  91.2   212.0  436.0  24.0

===== 支援中文 =====（時數單位：分鐘）
     games    q25  median    q75   pct
No   12915   65.0   184.0  313.0  54.6
Yes  10720  104.0   236.0  494.0  45.4

===== 支援英文 =====（時數單位：分鐘）
     games    q25  median    q75   pct
No     528  107.5   312.0  795.8   2.2
Yes  23107   81.0   205.0  379.0  97.8

===== 有完整配音 =====（時數單位：分鐘）
           games    q25  median    q75   pct
No         11803   74.0   198.0  377.0  49.9
Uncertain     98  108.2   194.5  311.5   0.4
Yes        11734   89.0   212.0  394.0  49.6

配音不確定（超過 30 種）筆數： 98
中位時數超過 60,000 分鐘（1,000 小時）筆數： 19
完成，圖表在：C:\Users\User\Documents\tvdi_project\eda_output

## eda.part5.py 輸出結果
PS C:\Users\User\Documents\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Documents\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi-project) PS C:\Users\User\Documents\tvdi_project> & 'c:\Users\User\Documents\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Documents\tvdi_project\eda_part5.py'

===== Genres：出現次數前 20 =====
                       games  median
item                                
Indie                  15835   195.0
Adventure              10129   212.0
Action                  9913   193.0
Casual                  7949   188.0
Simulation              6072   227.0
RPG                     5435   268.0
Strategy                5386   256.0
Early Access            1427   229.0
Free To Play            1108    81.5
Sports                   985   194.0
Racing                   798   166.5
Massively Multiplayer    312   193.5
Violent                  120   103.5
Gore                      87   107.0
Unknown                   60    62.0
Nudity                    35   158.0
Sexual Content            33   158.0
Utilities                 21   320.0
Animation & Modeling      11   440.0
Design & Illustration     11   440.0

===== Genres：時數中位數前 20（至少 100 款） =====
                       games  median
item                                
RPG                     5435   268.0
Strategy                5386   256.0
Early Access            1427   229.0
Simulation              6072   227.0
Adventure              10129   212.0
Indie                  15835   195.0
Sports                   985   194.0
Massively Multiplayer    312   193.5
Action                  9913   193.0
Casual                  7949   188.0
Racing                   798   166.5
Violent                  120   103.5
Free To Play            1108    81.5

===== Categories：出現次數前 20 =====
                              games  median
item                                       
Family Sharing                22041   211.0
Steam Achievements            16538   221.0
Steam Cloud                   11827   242.0
Steam Trading Cards            9272   242.0
Full controller support        7994   219.0
Multi-player                   5622   213.0
Partial Controller Support     3737   208.0
Co-op                          3337   226.0
Steam Leaderboards             2883   186.0
PvP                            2676   209.0
Remote Play Together           2397   186.0
Shared/Split Screen            2104   188.0
Online PvP                     2071   229.0
Online Co-op                   2068   262.0
Remote Play on TV              1562   209.5
Custom Volume Controls         1535   280.0
Stats                          1515   213.0
Steam Workshop                 1391   290.0
Playable without Timed Input   1282   277.0
Shared/Split Screen Co-op      1266   191.0

===== Categories：時數中位數前 20（至少 100 款） =====
                              games  median
item                                       
HDR available                   166   666.5
Surround Sound                  363   535.0
Adjustable Text Size            376   400.0
Subtitle Options                282   375.0
Adjustable Difficulty           895   340.0
LAN Co-op                       262   324.5
Save Anytime                    896   316.5
Stereo Sound                   1010   314.0
Camera Comfort                  889   303.0
Color Alternatives              538   292.0
Remote Play on Tablet           744   291.0
Steam Workshop                 1391   290.0
Custom Volume Controls         1535   280.0
Playable without Timed Input   1282   277.0
DualSense Controller Support    306   275.5
Online Co-op                   2068   262.0
Keyboard Only Option            482   259.5
DualShock Controller Support    330   257.0
In-App Purchases                606   255.5
Remote Play on Phone            596   253.0

===== Tags：出現次數前 20 =====
                games  median
item                         
Singleplayer    13431   218.0
Indie           12613   194.0
Adventure       10150   215.0
Action           9936   194.0
Casual           7984   195.0
2D               6081   214.0
Simulation       5728   227.0
Strategy         5483   250.0
RPG              5214   267.0
Atmospheric      5118   211.0
Story Rich       4846   246.0
Puzzle           4133   190.0
Multiplayer      4094   220.0
Exploration      3478   220.0
Pixel Graphics   3277   207.0
First-Person     3247   186.0
Anime            3160   235.5
Cute             3116   209.0
Fantasy          3109   263.0
Funny            3043   202.0

===== Tags：時數中位數前 20（至少 100 款） =====
                           games  median
item                                    
Grand Strategy               364   419.5
Deckbuilding                 399   394.0
Card Battler                 286   393.0
Roguelike Deckbuilder        179   393.0
Party-Based RPG              425   389.0
Auto Battler                 169   388.0
Strategy RPG                 526   378.0
Turn-Based Combat           1015   374.0
Colony Sim                   351   370.0
Diplomacy                    143   370.0
4X                           223   370.0
Open World Survival Craft    266   368.0
Farming Sim                  292   364.5
Automation                   289   364.0
Mining                       145   353.0
Idler                        332   349.5
Resource Management         1100   348.5
Tactical RPG                 423   348.0
Economy                      859   347.0
Capitalism                   253   343.0

缺 Tags 不納入比較：2044 筆

===== 文字類標籤 =====
      games  median  over_1000h  over_1000h_%
Tags                                         
有      2531   228.0           9         0.356
無     19060   205.0           6         0.031

===== 放置點擊類標籤 =====
      games  median  over_1000h  over_1000h_%
Tags                                         
有       560   259.5           3         0.536
無     21031   206.0          12         0.057

完成，圖表在：C:\Users\User\Documents\tvdi_project\eda_output

## eda.part6-7.py 輸出結果

PS C:\Users\User\Documents\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Documents\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi-project) PS C:\Users\User\Documents\tvdi_project> & 'c:\Users\User\Documents\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Documents\tvdi_project\eda_part6-7.py'

===== 6. 與遊玩時間中位數的 Spearman 相關 =====
原價       0.313
成就數      0.246
DLC數     0.201
交換卡牌     0.198
支援中文     0.151
文字語言數    0.150
是否免費    -0.137
上市天數    -0.124
配音語言數    0.075
多人模式     0.039
完整配音     0.033

特徵之間 |相關| >= 0.7 的組合：
文字語言數  支援中文    0.705
配音語言數  完整配音    0.934

===== 7. 依評價數分組（same_pct：平均＝中位數的比例%） =====
        games     q25  median    q75  same_pct  over_1000h  over_pct
評價數組別                                                               
0        2081   65.00   186.0  438.0     54.44           4     0.192
1-9       164   10.75    87.5  222.0     91.46           0     0.000
10-49    2016   18.75   128.0  266.0     76.88           1     0.050
50-499  10159   57.00   177.0  312.0     47.69           9     0.089
500以上    9215  140.00   252.0  514.0      8.65           5     0.054

平均＝中位數：8475 筆（35.86%）
平均＝中位數：時數中位數 105.0，超過1000小時 8 筆
平均≠中位數：時數中位數 243.0，超過1000小時 11 筆
支援文字語言超過 30 種的筆數： 152

完成，熱力圖：C:\Users\User\Documents\tvdi_project\eda_output\heatmap_spearman.png