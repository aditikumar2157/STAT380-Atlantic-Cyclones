from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor
c=Canvas('output/Atlantic_Cyclones.pdf',pagesize=(612,792),invariant=1)
c.setTitle('North Atlantic cyclone frequency and intensity, 1980–2025')
navy='#16334a'
green='#006e69'
n=0
def label(x,y,t,size=10,font='Helvetica-Bold',color=navy):
    c.setFillColor(HexColor(color));c.setFont(font,size);c.drawString(x,y,t)
def page(section,title):
    global y,n
    if n: c.showPage()
    n+=1
    label(54,750,'STAT 380    /    SECTION 002                                      GROUP 11     •     FALL 2026',10,color=green)
    c.setStrokeColor(HexColor('#b9cdcf'));c.line(54,737,558,737);c.line(54,51,558,51)
    label(54,32,'NORTH ATLANTIC CYCLONES     /     1980–2025',9,color=green)
    label(532,32,'%02d'%n)
    label(54,710,section.upper(),10,color=green)
    label(54,676,title,23)
    y=653
def p(t,size=11.5,font='Helvetica',color=navy):
    global y
    a=Paragraph(t,ParagraphStyle('p',fontName=font,fontSize=size,textColor=HexColor(color),leading=size*1.39))
    h=a.wrap(504,720)[1];y-=h;a.drawOn(c,54,y);y-=11
    assert y>=44,(n,y,t[:30])
def h(t):p(t,13,'Helvetica-Bold',green)
def fig(k,t,cap):
    global y
    p(t,11,'Helvetica-Bold')
    y-=214;c.drawImage('output/'+k+'.png',54,y,504,214);y-=5
    p(cap,10,'Helvetica-Oblique',green)
def table(title,rows,pos):
    global y
    p(title,11,'Helvetica-Bold')
    for i,row in enumerate(rows.split('|')):
        y-=23;c.setFillColor(HexColor(navy if not i else '#edf4f4' if i%2 else '#f8fafb'));c.rect(54,y,504,23,fill=1,stroke=0)
        for x,v in zip(pos,row.split('/')): label(62+x,y+7,v,10,'Helvetica' if i else 'Helvetica-Bold',navy if i else '#ffffff')
    y-=15
page('01    /    Introduction','Have Atlantic cyclones become stronger?')
p('North Atlantic storm frequency and peak wind speeds, 1980–2025',15,'Helvetica-Bold',green)
p('Pranathi Kovvuru, Shaan Patel, Aditi Kumar and Tessa Cope',11,'Helvetica-Oblique')
p('In 2005 and 2020, the North Atlantic archive recorded 31 storms each. Both seasons had a median peak wind of 60 knots. In 1998, just 14 storms appeared in the archive, yet the median reached 82.5 knots, the highest in our study. A busy season and a season of unusually strong storms can be very different.')
h('Research questions')
p('<b>Frequency.</b> How has the number of distinct storms recorded per North Atlantic season changed since 1980? Does the pattern persist if we count only storms reaching higher wind speeds?')
p('<b>Intensity.</b> How has the median of individual storm peak winds changed across seasons? Do we reach the same conclusion when we give each storm equal weight or examine the strongest winds?')
h('What we found')
p('Across 46 seasons, the fitted count rose by 1.28 storms per decade. The seasonal median rose by an estimated 2.07 knots per decade, but its main confidence interval just crossed zero. The answer for intensity depends on which part of the wind distribution we examine.')
p('The average peak wind across individual storms increased by 3.19 knots per decade. Seasons also recorded more storms reaching 96 knots, even as a share of all storms. These findings make the upper end of the distribution important to the interpretation.')
p('We study the historical record. The data cannot separate changes in observing practices from changes in the storms themselves or identify the contribution of climate change.')
page('02    /    Data and preparation','From track observations to storms')
p('We used Python [7] to analyze the North Atlantic CSV from NOAA’s International Best Track Archive for Climate Stewardship (IBTrACS), version 4r01 [1, 2]. Each row describes a storm at a point in time. We removed the units row, kept the basin code NA as text and selected 1980 through 2025. The 2026 records were provisional when we downloaded the file on December 15, 2026.')
table('Table 1. Observations retained at each stage','Stage/Rows/Unit or decision|North Atlantic file/128,186/Track observations across all years|1980–2025/41,500/All selected track observations|Available winds/41,466/Numeric USA_WIND readings|Season and SID/743/One peak per storm|Annual summaries/46/One record per season',[0,170,246])
p('Table 1 separates the date restriction from aggregation. We converted USA_WIND to numeric knots and ignored 34 missing readings when finding maxima. Every storm had a valid wind. A missing observation near the true peak could still lower a recorded maximum.')
h('Why the unit of analysis matters')
p('A season and storm identifier (SID) together define one storm. Names can recur. An individual track contributed between 3 and 191 rows, so a regression on all observations would give much more weight to long tracks. We kept the largest wind per identifier and counted each identifier once. The seasonal median is the middle of those peaks, averaging the middle pair for even counts.')
h('What counts as an Atlantic storm?')
p('We retained entire tracks in the basin file to match the presentation. All selected rows were main tracks, including 273 observations coded East Pacific. A full-track peak can occur outside the Atlantic or outside a tropical stage. We therefore repeated the analysis using only Atlantic observations with US status TD, TS or HU (tropical depression, tropical storm or hurricane). This left 721 storms with qualifying winds.')
page('03    /    Exploration','How much do storm counts vary?')
fig('count','Figure 1. Distinct storm identifiers per season','Each bar counts one season’s storms. The orange line shows the fitted linear trend for 1980–2025.')
p('Figure 1 shows a gradual rise against large swings. The lowest count was six in 1983. The two peaks of 31 were separated by 15 years. The drop from 31 storms in 2005 to 10 in 2006 was much larger than the fitted change over the entire study period, about six storms.')
table('Table 2. Average seasonal activity in two equal periods','Seasons/Storms/At least 64 kt/At least 96 kt/Median wind (kt)|1980–2002/14.30/6.00/2.22/56.20|2003–2025/18.00/7.96/3.61/60.76',[0,104,180,287,391])
p('Table 2 gives each season equal weight. The later half averaged 3.70 more storms per season. Counts rose at both wind thresholds, which makes an increase confined to newly detected weak storms an incomplete explanation. The last column averages annual medians, so a season with six storms has the same weight as a season with 31.')
p('These halves summarize the record without choosing a dividing year around a peak. They do not establish a sudden change in 2003.')
page('04    /    Exploration','What does the median leave out?')
fig('median','Figure 2. Median of storm peak winds by season','Points represent seasonal medians in knots (kt). The orange line is the fitted trend. The vertical axis starts above zero.')
p('In Figure 2, the median ranges from 35 knots in 1987 to 82.5 in 1998. The change from 40 in 1997 to 82.5 in 1998 illustrates how quickly the center can move when there are few storms. Those seasons had nine and fourteen storms, respectively.')
h('Two seasons with the same middle')
p('In 2005 and 2020, the sixteenth storm in ascending order of peak wind reached 60 knots. Each season also had seven storms reaching at least 96 knots. Yet their strongest storms peaked at 160 and 135 knots, respectively. A 25-knot difference at the top is invisible to both the median and the threshold count.')
p('Across all 743 storms, the lower quartile, median and upper quartile were 40, 55 and 85 knots. The mean was 65.95 knots. High winds pull the average upward, while the median is less sensitive to their magnitude. Adding weak tracks could also lower a median even if the strongest storms stayed the same.')
p('We keep the seasonal median as our original measure and use storm-level means, threshold counts and shares to examine what it misses.')
page('05    /    Statistical approach','Estimating change per decade')
p('For each seasonal outcome, we fit an ordinary least squares regression on decades since 1980. The intercept estimates the 1980 level and the slope estimates the average change over ten years. We use a straight line to summarize the observed period. An additive slope makes the size of a change in counts easy to interpret, but extrapolating it could yield impossible counts.')
p('The archive describes the selected seasons directly. Our intervals concern the underlying linear trend across comparable seasons under similar observing conditions. They measure variation around the fitted line and cannot account for systematic errors in the archive.')
table('Table 3. Primary seasonal regressions, 46 observations each','Outcome/Change per decade/95% interval/p-value/R²|Storm count/+1.28 storms/0.06 to 2.50/0.040/0.107|Median peak wind/+2.07 kt/−0.03 to 4.16/0.053/0.074',[0,137,273,393,459])
p('Table 3 uses two-sided t tests of zero slope with 44 degrees of freedom and HC3 standard errors [4]. HC3 allows unequal residual variances and adjusts for the leverage of individual seasons. It assumes independent seasons. We examine sensitivity to that assumption on page 8.')
h('How strong is the evidence?')
p('The fitted count rises from 13.27 to 19.03 over 4.5 decades. Its interval allows anything from very little growth to 2.50 additional storms per decade. Year explains only 10.7% of variation in counts, so the trend tells us little about a particular season.')
p('The median estimate implies a fitted gain of about 9.3 knots across the record. Its interval includes near-zero change and a sizable increase. The two p-values fall on opposite sides of 0.05, but their closeness gives little reason to treat one result as certain and the other as evidence of no change.')
h('Secondary comparisons')
p('We added other outcomes after reviewing the presentation feedback. Their intervals are exploratory and unadjusted for multiple comparisons. The outcomes share storms, so agreement across models is not independent confirmation.')
page('06    /    Storm-level analysis','Giving each storm equal weight')
fig('peak','Figure 3. Individual peak winds and fitted mean by season','Each dot represents a storm. Identical observations overlap. The orange line estimates mean peak wind at each date.')
p('Figure 3 shows a wide range of winds in most years. We fit peak wind on time using all 743 storm records. Storms in one season may share ocean and atmospheric conditions, so we clustered standard errors by season. This allows correlated errors within each of 46 seasons and assumes independence between seasons [5].')
h('A stronger trend in the average')
p('Mean storm peak wind increased by an estimated <b>3.19 knots per decade</b> (95% interval 1.61 to 4.77, p &lt; 0.001). This amounts to about 14.4 knots over the observed span. The model gives a season with 30 storms three times the weight of a season with ten.')
p('To separate weighting from the choice of statistic, we also regressed annual mean peak wind on time. With equal weight per season, the slope was 3.35 knots per decade (95% interval 1.75 to 4.96). The two estimates are close. Both exceed the median slope, consistent with larger changes away from the center.')
p('We did not formally test the difference between slopes. The next analysis looks directly at whether more storms reached high winds.')
page('07    /    High winds','How often did winds reach 96 knots?')
fig('96','Figure 4. Annual number of storms with a peak of at least 96 knots','A storm counts once, regardless of how long it stayed above the threshold. Orange shows the fitted count.')
p('We chose 64 and 96 knots as fixed benchmarks for higher winds. We apply them to the full track, so these are wind exceedances, not official counts by hurricane category. Figure 4 shows substantial year-to-year variation even at the higher cutoff.')
table('Table 4. Secondary annual trends, 1980–2025','Annual outcome/Change per decade/95% interval|Number reaching 64 kt/+0.78 storms/0.18 to 1.38|Number reaching 96 kt/+0.58 storms/0.26 to 0.89|Share reaching 96 kt/+2.33 percentage points/0.69 to 3.97|Highest peak wind/+5.56 kt/0.70 to 10.41',[0,187,369])
p('A larger storm count creates more chances for an extreme wind. Table 4 addresses this by dividing each season’s 96-knot count by all storms that season. The fitted share also rose. The annual maximum is less precise, and its rise could partly reflect the greater number of storms available to set a high value.')
page('08    /    Diagnostics','How sensitive are the trends?')
fig('diagnostics','Figure 5. Seasonal departures from the two primary fitted lines','Each residual is divided by its series’ sample standard deviation. Positive values indicate outcomes above the fitted line.')
p('Figure 5 highlights large count residuals in 2005 and 2020. Dropping one year at a time gave count slopes of 0.99 to 1.53 storms per decade and median slopes of 1.66 to 2.34 knots per decade. Dropping both busy years lowered the count slope to 0.93 (95% interval −0.16 to 2.02). The direction persisted, but the evidence weakened.')
h('Dependence between seasons')
p('Lag-one residual correlations were 0.02 for frequency and −0.29 for median wind. The latter suggests some alternation between high and low values. HC3 does not account for this. We recomputed intervals using Newey–West standard errors with two annual lags, Bartlett weights and a small-sample correction [6].')
p('The count interval became 0.18 to 2.38 storms per decade. The median interval narrowed to 0.40 to 3.73 knots per decade, excluding zero. Negative short-term correlation can narrow an interval. With only 46 observations, the choice of covariance estimate matters. We regard the median trend as suggestive.')
p('The plot also shows runs of low early wind values. Short-lag corrections cannot rule out longer cycles, changes in observation quality or a nonlinear trend.')
page('09    /    Interpretation','What changes in recent seasons?')
table('Table 5. Estimated change per decade under alternative definitions','Sample/Count (95% interval)/Median wind in kt (95% interval)|1980–2025/1.28 (0.06, 2.50)/2.07 (−0.03, 4.16)|1990–2025/1.77 (0.25, 3.28)/1.16 (−2.28, 4.61)|2000–2025/0.56 (−2.27, 3.39)/0.64 (−3.78, 5.07)|Atlantic tropical stages¹/1.11 (−0.08, 2.29)/1.94 (−0.44, 4.32)',[0,158,303])
p('¹ Full period, with peaks and counts restricted to Atlantic TD, TS and HU observations.',10,'Helvetica-Oblique')
p('Table 5 shows why we kept 1980 as the main start date. The original window gives more seasons and a longer time span over which to estimate a trend. The 26 seasons since 2000 yield smaller slopes and wide intervals. Even the 96-knot count slope falls to 0.16 per decade (−0.67 to 1.00). These overlapping windows cannot establish that growth has stopped.')
p('Restricting the tracks to Atlantic tropical stages also weakens the frequency result. The positive slope remains, but the lower confidence bound slips below zero. Statements about all recorded tracks are more defensible than a claim about the precise rate of change in tropical systems.')
h('Why do the peaks and dips occur?')
p('We can describe which storms contributed. Between 2005 and 2006 the count fell by 21. Ten of that decline came from storms reaching 64 knots (15 down to five), and eleven from weaker storms (16 down to five). The change therefore extended across both groups.')
p('Our data do not include an El Niño or La Niña index. Wind shear and ocean temperature are plausible factors to study alongside the tracks, but the time regression cannot tell us which conditions produced individual peaks or dips.')
h('Limits of the record')
p('Improved observation systems can identify short-lived storms that previously escaped detection [3]. The same selection rule in every year cannot guarantee constant detection. Changes in wind estimation or sampling near a peak may affect intensity as well. Neither the trend nor the high-wind comparison isolates an effect of climate change.')
page('10    /    Conclusion and appendix','What the record supports')
p('From 1980 through 2025, the North Atlantic file recorded more storms per season on average. The clearest intensity pattern was in mean peak winds and the frequency of high winds. For the typical storm in a typical season, the median provides weaker evidence of an increase. The estimates since 2000 leave considerable uncertainty about recent trends.')
h('Appendix A. Response to presentation feedback')
p('<b>Sample size and unusual years.</b> Table 1 accounts for the change from track rows to storms. Figures 1 and 5 and the 2005–2006 comparison show what drove the largest swings in the counts and how much influential years affected the slope.')
p('<b>Choice of outcome.</b> We retained the median for continuity, added the individual-storm regression in Figure 3 and examined counts, shares and maxima in Table 4. Table 5 addresses the suggestion to focus on recent seasons. Page 9 discusses detection and the limits of climate attribution.')
p('<b>Further questions.</b> Pressure and wind could be paired at the same observation time to study their relationship. A month-by-year analysis could test for shifts in timing. Rapid intensification requires changes over fixed time intervals, while accumulated cyclone energy requires repeated winds to capture duration. A single peak cannot answer either question. We kept these as extensions to the two original questions.')
h('References')
for item in [
'[1] NOAA National Centers for Environmental Information. International Best Track Archive for Climate Stewardship (IBTrACS), v04r01, North Atlantic CSV. Accessed December 15, 2026. https://www.ncei.noaa.gov/products/international-best-track-archive',
'[2] NOAA NCEI. IBTrACS v04 column documentation. https://www.ncei.noaa.gov/sites/default/files/2021-07/IBTrACS_v04_column_documentation.pdf',
'[3] Villarini, G., Vecchi, G. A., Knutson, T. R., &amp; Smith, J. A. (2011). Is the recorded increase in short-duration North Atlantic tropical storms spurious? Journal of Geophysical Research, 116, D10114. doi:10.1029/2010JD015493.',
'[4] MacKinnon, J. G., &amp; White, H. (1985). Some heteroskedasticity-consistent covariance matrix estimators with improved finite sample properties. Journal of Econometrics, 29, 305–325.',
'[5] Cameron, A. C., &amp; Miller, D. L. (2015). A practitioner’s guide to cluster-robust inference. Journal of Human Resources, 50, 317–372.',
'[6] Newey, W. K., &amp; West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica, 55, 703–708.',
'[7] Software used throughout. Python Software Foundation, Python 3.12.16. NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, statsmodels 0.15.0, Matplotlib 3.10.8 and ReportLab 4.4.10. Project links in README.']:p(item,9.1)
c.save()
