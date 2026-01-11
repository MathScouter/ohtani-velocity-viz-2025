import pandas as pd
import matplotlib.pyplot as plt
from joypy import joyplot
from matplotlib import cm
from pybaseball import statcast_pitcher, playerid_lookup

# 1. 大谷選手のIDを取得
print("大谷選手のIDを検索中...")
ohtani_id_info = playerid_lookup('ohtani', 'shohei')
mlbam_id = ohtani_id_info['key_mlbam'].values[0]

# 2. 2025年の実データをStatcastから取得
print("Statcastから2025年の投球データを取得中...")
# 2025年シーズン全期間を対象
df_raw = statcast_pitcher('2025-03-20', '2025-10-31', player_id=mlbam_id)

# 3. データの整理
pitch_map = {
    'FF': '4-Seam Fastball',
    'ST': 'Sweeper',
    'FS': 'Splitter',
    'SI': 'Sinker',
    'SL': 'Slider',
    'FC': 'Cutter',
    'CU': 'Curveball'
}
df = df_raw.copy()
df['Pitch Name'] = df['pitch_type'].map(pitch_map)
df = df.dropna(subset=['Pitch Name', 'release_speed'])

# 平均速度順に並び替え
avg_speeds = df.groupby('Pitch Name')['release_speed'].mean().sort_values(ascending=False)
df['Pitch Name'] = pd.Categorical(df['Pitch Name'], categories=avg_speeds.index, ordered=True)
df = df.sort_values('Pitch Name')

# 4. リッジラインプロットの描画
print("可視化を作成中...")
fig, axes = joyplot(
    df, 
    by="Pitch Name", 
    column="release_speed", 
    colormap=cm.RdYlBu_r, 
    fade=True, 
    grid=True, 
    figsize=(12, 8),
    title="2025 Shohei Ohtani: Pitch Velocity Staircase\n(Data from Statcast)"
)

# 5. レイアウトの仕上げと見切れ対策
plt.xlabel("Release Speed (mph)", fontsize=14, fontweight='bold')

# 各サブプロットに100マイル線を引く
for i, ax in enumerate(axes):
    ax.axvline(x=100, color='red', linestyle='--', alpha=0.3)
    if i == len(axes) - 1:
        ax.text(100.2, 0.1, "100 mph", color='red', fontweight='bold')

# 下部のラベル（x軸）が見切れないように余白を調整
plt.subplots_adjust(bottom=0.12)

plt.show()