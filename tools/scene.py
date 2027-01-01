"""Scene teasers for the three parts and the transition into feedback."""
def scene(i):
 title,body=[
 ('一座桥，还是两座桥？','上路只过一座石桥，下路要过两座吊桥。假如石桥要走九秒，吊桥每座只用三秒，桥外耗时相同。你会改走哪条路？'),
 ('先抽签，还是先看颜色？','一人玩一局，签背面写着新手或熟练，黄色代表赢了。要算赢家里新手占几成，分母该数碗里原有的全部签，还是只数黄签？'),
 ('多一道光，能多赢几局？','右边的旋钮亮了一圈。假如先让大家练熟左边的，再换到右边，就算每个人都进步了，你怎么分清是灯的功劳，还是多练了一遍？'),
 ('把同一个问题交给机械臂','相机每秒拍二十帧，机械臂搬十次方块。一次搬运留下上百帧。要算一次就放准的比例，分母该数画面，还是数搬运？')][i-1]
 return (r'\par\begin{minipage}[c]{.55\linewidth}\includegraphics[width=\linewidth]{../../assets/discrete/art'+str(i)+r'.jpg}\end{minipage}\hfill\begin{minipage}[c]{.42\linewidth}\sffamily\fontsize{11.5}{16.7}\selectfont{\bfseries\color{rust}'+title+r'\par}\vspace{2pt}'+body+r'\par\end{minipage}\par')
