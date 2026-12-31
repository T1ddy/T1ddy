"""Nguồn của script.json và facts.json. python3 write.py"""
import json
from pathlib import Path
RING = 'https://dougfischer3.substack.com/p/ringside-where-does-the-money-go'; COMP = 'https://compound.ie/sport/boxing/how-professional-boxers-get-paid/'
IRS = 'https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill'; SSA = 'https://www.ssa.gov/oact/cola/cbb.html'
left = 100000 - 20000 - 10000 - 2000 - 3000 - 15000; se = left * .9235 * .153; inc = left - se / 2 - 16100; tax = 1240 + (inc - 12400) * .12; keep = left - se - tax
assert (left, round(se, -2), round(tax, -2), round(keep, -2), round(keep / 52, -1)) == (50000, 7100, 3400, 39500, 760)
src = lambda v, *u: dict(value=v, sources=list(u), primary=False); one = lambda v, u: dict(value=v, sources=[u], primary=True); eg = lambda v, n: dict(value=v, sources=[], example=True, note=n)
FACTS = dict(
 purse=eg('$100,000', 'Tiền thưởng giả định, chọn số tròn cho dễ theo dõi'),
 mgr=one('20% 10% 30%', RING), mgr_eg=eg('$20,000 $80,000', '100.000 x 20%; còn 80.000'), cap=one('a third (33 1/3%)', 'https://www.leg.state.nv.us/nac/NAC-467.html'),
 trainer=src('10%', RING, COMP), trainer_eg=eg('$10,000 $70,000', '100.000 x 10%; còn 70.000'),
 cut=one('2%', RING), cut_eg=eg('$2,000 $68,000', '100.000 x 2%; còn 68.000'),
 belt=one('3%', 'https://www.wboboxing.com/wp-content/uploads/2020/02/WBO-Regulations-of-World-Championship-Contests21830.pdf'), belt_eg=eg('$3,000 $65,000', '100.000 x 3%; còn 65.000'), belts=one('4 12%', RING),
 spar=one('$1,000', COMP), camp=eg('8 $15,000 $50,000', 'Giả định trại tập 8 tuần hết 15.000: tập đối kháng, đi lại, ăn ở. Còn 50.000'), half=eg('50% $50,000 $100,000', '50.000 / 100.000'),
 setax=one('15.3%', SSA), irs=one('$16,100 10% 12%', IRS), tax=eg('$10,500 $39,500', f'Người Mỹ độc thân, không thu nhập khác, năm thuế 2026, chưa tính giảm trừ khác. SE {se:.0f} + thuế liên bang {tax:.0f}; giữ {keep:.0f}'),
 week=eg('$760 $39,500 52', '39.500 / 52 = 760'), ring=one('35% 50%', RING),
 ortiz=src('2011 $2 million', 'https://www.mlive.com/mayweather/2011/09/victor_ortizs_purse_set_at_2_m.html', 'https://www.badlefthook.com/2011/9/16/2430399/mayweather-vs-ortiz-purse-report-floyd-guaranteed-25-million-ortiz-2-million'),
 claim=one('$200,000', 'https://athlonsports.com/boxing/victor-ortiz-claims-3-3-million-floyd-mayweather-payday-shrunk-by-an-astonishing-94'),
 law=one('2000', 'https://www.govinfo.gov/content/pkg/PLAW-106publ210/html/PLAW-106publ210.htm'),
 min=src('2026 $200', 'https://www.espn.com/boxing/story/_/id/50745271/trump-signs-ali-boxing-act-minimum-earnings-benefits', 'https://www.washingtonpost.com/sports/boxing-mma/2026/12/10/trump-boxing-federal-law/406129b0-f4f6-11f1-86fa-1c77a3d526b5_story.html'), four=eg('$800 4', '4 hiệp x 200'),
 max=eg('$36,700', 'Quản lý lấy một phần ba (33.333): 100.000 - 33.333 - 10.000 - 2.000 - 3.000 - 15.000 = 36.667'),
 mil=one('$1 million $390,000 39%', RING), promo=one('10% 25%', RING), order=eg('20% $100,000 $20,000 $15,000 $17,000 $3,000', '20% x 100.000 = 20.000; 20% x (100.000 - 15.000) = 17.000; lệch 3.000'))
S = '''
o1|purse|A boxer wins the biggest fight of his life. The papers say he made $100,000.|Một võ sĩ thắng trận lớn nhất đời. Báo viết anh kiếm được 100.000 đô.
o2|week,tax|By the time everybody else has been paid, he has made about $760 a week.|Đến khi mọi người khác được trả xong, anh kiếm được khoảng 760 đô một tuần.
o3||Nobody robbed him. Nobody broke a law. This is the business working exactly as designed.|Không ai cướp của anh. Không ai phạm luật. Đây là cách nghề này vận hành, đúng như thiết kế.
o4||So let's do something the headlines never do. Let's follow the money out of the door, one hand at a time.|Vậy hãy làm điều mà tít báo không bao giờ làm: đi theo đồng tiền ra khỏi cửa, qua từng bàn tay.
r1||First, the rules. Our boxer is made up. The cuts are not.|Trước hết là luật chơi. Võ sĩ này là hư cấu. Các khoản bị cắt thì có thật.
r2||Every contract is different, so I'm using common rates, and every source is in the description.|Mỗi hợp đồng một khác, nên mình dùng mức phổ biến, và mọi nguồn đều nằm ở phần mô tả.
r3|purse|On the table, $100,000. Title fight. Las Vegas. He won.|Trên bàn là 100.000 đô. Trận tranh đai. Las Vegas. Anh đã thắng.
m1||The first hand belongs to the manager.|Bàn tay đầu tiên là của người quản lý.
m2||The manager finds the fights, argues about the money, and answers the phone at two in the morning.|Quản lý tìm trận, mặc cả tiền, và nghe điện thoại lúc hai giờ sáng.
m3|mgr|The Ring magazine puts the usual cut somewhere between 10% and 30%.|Tạp chí The Ring cho biết mức thường gặp nằm đâu đó giữa 10% và 30%.
m4|cap|In Nevada, the rules stop managers at one third of what the fighter earns in the ring. One third. That's the limit, not a typo.|Ở Nevada, luật chặn phần của quản lý ở một phần ba số tiền võ sĩ kiếm trên võ đài. Một phần ba. Đó là mức trần, không phải gõ nhầm.
m5|mgr,mgr_eg|We'll be kind and say 20%. That's $20,000. Now there's $80,000 on the table.|Ta tử tế một chút, tính 20%. Tức là 20.000 đô. Trên bàn còn 80.000.
m6||Notice something. That cut came off the top. Before rent. Before tax. Before a single bandage.|Để ý nhé. Khoản đó cắt từ trên đỉnh. Trước tiền nhà. Trước thuế. Trước cả một miếng băng gạc.
t1||Second hand. The trainer.|Bàn tay thứ hai. Huấn luyện viên.
t2|trainer|This is the person who actually taught him to fight, and the traditional number is 10%.|Đây mới là người dạy anh đánh, và con số truyền thống là 10%.
t3|trainer_eg|Another $10,000. We're at $70,000.|Thêm 10.000 đô. Còn 70.000.
t4||If you ask me, this is the best money he spends all year. Hold on to that thought.|Theo mình, đây là khoản đáng tiền nhất anh chi cả năm. Giữ ý này lại nhé.
c1||Third hand. The cutman.|Bàn tay thứ ba. Người cầm máu.
c2||One minute. That's how long he gets between rounds to close a wound with a cotton swab, some pressure, and very calm hands.|Một phút. Đó là thời gian giữa hai hiệp để anh ta khép vết thương bằng que bông, lực ép và đôi tay rất bình tĩnh.
c3|cut,cut_eg|Some charge a flat fee. The Ring's example uses 2%, so that's $2,000. We're at $68,000.|Có người lấy giá cố định. Ví dụ của The Ring dùng 2%, tức 2.000 đô. Còn 68.000.
b1||Now my favorite. The belt.|Giờ đến khoản mình thích nhất. Cái đai.
b2||You'd think winning a world title comes with a prize. It comes with an invoice.|Bạn tưởng vô địch thế giới sẽ được thưởng. Không, bạn được nhận hóa đơn.
b3||The organization that owns the belt charges a sanctioning fee. The boxer pays it.|Tổ chức sở hữu cái đai thu một khoản phí công nhận. Người trả là võ sĩ.
b4|belt,belt_eg|In the World Boxing Organization's rule book, it's 3% of the purse. $3,000. We're at $65,000.|Trong bộ luật của WBO, phí là 3% tiền thưởng. 3.000 đô. Còn 65.000.
b5|belts|And if you hold all 4 major belts, The Ring points out that you can pay all four. That's 12%, for being too good at your job.|Còn nếu giữ cả 4 đai lớn, The Ring lưu ý bạn có thể phải trả cả bốn. Tức 12%, chỉ vì làm việc quá giỏi.
k1||So far we've only paid people who take a percentage. Now come the receipts.|Đến giờ ta mới trả những người ăn phần trăm. Giờ đến lượt hóa đơn.
k2|camp|Training camp. Say, 8 weeks.|Trại tập. Cứ cho là 8 tuần.
k3||You need people to punch you. They would like to be paid for that.|Bạn cần người đến đấm mình. Họ cũng muốn được trả tiền cho việc đó.
k4|spar|Good sparring partners can start around $1,000 a week, each, before you've fed anybody.|Bạn tập tốt có thể từ khoảng 1.000 đô một tuần mỗi người, trước khi bạn cho ai ăn.
k5||Then flights. Beds. Food. A gym. A strength coach. Medical tests.|Rồi vé máy bay. Chỗ ngủ. Đồ ăn. Phòng tập. Huấn luyện viên thể lực. Xét nghiệm.
k6|camp|Nobody publishes a standard bill, so this number is mine. $15,000, and that is a careful camp, not a fancy one.|Không ai công bố hóa đơn chuẩn, nên con số này là của mình. 15.000 đô, và đó là một trại tập dè sẻn, không hề sang.
k7||Here's the cruel part. Most of that is spent before the fight. If he gets hurt in the last week, the receipts don't disappear. The purse does.|Phần tàn nhẫn đây. Hầu hết số đó phải chi trước trận. Nếu anh chấn thương ở tuần cuối, hóa đơn không biến mất. Tiền thưởng thì có.
h1|half|So, $50,000 left. Exactly half.|Vậy là còn 50.000 đô. Đúng một nửa.
h2||And he hasn't met the last guest yet.|Mà anh còn chưa gặp vị khách cuối cùng.
x1||A boxer usually isn't an employee. No company takes tax out of his check. No company adds anything, either.|Võ sĩ thường không phải nhân viên. Không công ty nào trừ thuế giúp anh. Cũng chẳng công ty nào góp thêm gì.
x2|setax|So in America he pays both halves of Social Security and Medicare himself. That's 15.3% on most of his profit.|Nên ở Mỹ, anh tự trả cả hai nửa An sinh xã hội và Medicare. Tức 15,3% trên phần lớn lợi nhuận.
x3|irs|Then comes regular income tax.|Rồi mới đến thuế thu nhập thông thường.
x4|tax,irs|I ran it for a single man with no other income. Roughly $10,500 to the federal government. Zero state tax if he lives in Nevada.|Mình tính cho một người độc thân, không thu nhập khác. Khoảng 10.500 đô cho chính phủ liên bang. Không thuế tiểu bang nếu anh sống ở Nevada.
x5||A good accountant could shave that down. A bad one could make it a documentary.|Kế toán giỏi có thể giảm bớt. Kế toán dở có thể biến nó thành phim tài liệu.
x6|tax|He keeps about $39,500.|Anh giữ được khoảng 39.500 đô.
w1|ring|And that isn't a horror story. The Ring says fighters typically walk away with 35% to 50% of the purse you read about. Our guy is normal.|Và đó chưa phải chuyện kinh dị. The Ring nói võ sĩ thường mang về 35% đến 50% số tiền bạn đọc trên báo. Anh chàng này hoàn toàn bình thường.
w2|week|Now, a big fight like this might come once a year. Divide $39,500 by 52 weeks.|Một trận lớn thế này có khi mỗi năm một lần. Lấy 39.500 đô chia cho 52 tuần.
w3|week|$760 a week.|760 đô một tuần.
w4||To be hit in the head, professionally, by somebody who trained two months to do it well.|Để bị đánh vào đầu, một cách chuyên nghiệp, bởi người đã tập hai tháng để làm việc đó cho giỏi.
v1||Let's make it worse.|Giờ làm cho tệ hơn nhé.
v2|max,cap|Give him a manager who takes the legal maximum, one third. Same trainer, same belt, same camp. About $36,700 is left. And that's before tax.|Cho anh một quản lý lấy đúng mức trần, một phần ba. Vẫn huấn luyện viên đó, cái đai đó, trại tập đó. Còn khoảng 36.700 đô. Mà chưa tính thuế.
v3||Same fight. Same win. Same headline.|Vẫn trận đó. Vẫn chiến thắng đó. Vẫn tít báo đó.
v4|mil|Now make it bigger. The Ring ran the numbers on a $1 million purse, and its fighter kept $390,000. That's 39%.|Giờ cho to hơn. The Ring tính thử với tiền thưởng 1 triệu đô, và võ sĩ của họ giữ được 390.000. Tức 39%.
v5||So in that example, a bigger fight didn't buy him a bigger share. It bought him a bigger table, with the same people sitting at it.|Vậy trong ví dụ đó, trận lớn hơn không mua được phần chia lớn hơn. Nó mua một cái bàn to hơn, với đúng những người cũ ngồi quanh.
v6|promo|And I left somebody out. The promoter. If that cut isn't settled when the fight is made, The Ring says it can take another 10% to 25%.|Mà mình còn bỏ sót một người. Nhà tổ chức. Nếu phần đó không chốt lúc lập trận, The Ring nói nó có thể lấy thêm 10% đến 25%.
v7||Some hands only show up when you forget to ask who's coming.|Có những bàn tay chỉ xuất hiện khi bạn quên hỏi ai sẽ đến.
z1||Does this happen to famous fighters? Here's one who says it did.|Chuyện này có xảy ra với võ sĩ nổi tiếng không? Đây là một người nói là có.
z2|ortiz|In 2011, Victor Ortiz fought Floyd Mayweather. His purse, on file with Nevada, was $2 million.|Năm 2011, Victor Ortiz đấu với Floyd Mayweather. Tiền thưởng của anh, theo hồ sơ ở Nevada, là 2 triệu đô.
z3|claim|Years later, Ortiz said he cleared about $200,000.|Nhiều năm sau, Ortiz nói anh thực nhận khoảng 200.000 đô.
z4||That's his account. I haven't found paperwork that confirms it, so treat it as his side of the story.|Đó là lời kể của anh. Mình chưa tìm được giấy tờ xác nhận, nên hãy coi đây là câu chuyện từ phía anh.
z5||But look at what he describes. Not one big thief. Just a lot of deductions, and a check that arrived smaller than the number in his head.|Nhưng hãy nhìn điều anh mô tả. Không phải một tên trộm lớn. Chỉ là rất nhiều khoản trừ, và tấm séc nhỏ hơn con số trong đầu anh.
z6||That's the real trap. Not the cuts. The surprise.|Đó mới là cái bẫy thật. Không phải các khoản cắt. Mà là sự bất ngờ.
l1|law|There's a law about surprises. Since 2000, American promoters have had to tell a boxer what they're making from his fight, and what they're charging him.|Có luật về sự bất ngờ đó. Từ năm 2000, nhà tổ chức ở Mỹ phải cho võ sĩ biết họ kiếm được gì từ trận đấu và đang tính phí anh những gì.
l2|min|And in December 2026, a new law set a minimum: $200 a round, once it takes effect.|Và tháng 12 năm 2026, một luật mới đặt mức tối thiểu: 200 đô mỗi hiệp, khi có hiệu lực.
l3|four|For a beginner in a 4 round fight, that's $800. Before the hands start arriving.|Với người mới đánh trận 4 hiệp, đó là 800 đô. Trước khi những bàn tay bắt đầu tìm đến.
p1||So here's how I think about it now.|Nên giờ mình nghĩ về chuyện này thế này.
p2||A purse is not a salary. A purse is revenue.|Tiền thưởng không phải tiền lương. Tiền thưởng là doanh thu.
p3||The boxer isn't the worker. He's a small company, with a payroll, a travel budget, a tax bill, and one product that bruises.|Võ sĩ không phải người làm thuê. Anh là một công ty nhỏ, có bảng lương, tiền đi lại, hóa đơn thuế, và một sản phẩm biết bầm tím.
p4||The ones who go broke often spend the revenue. The ones who don't, spend the profit.|Người phá sản thường tiêu doanh thu. Người không phá sản thì tiêu lợi nhuận.
p5||Remember the trainer? Best money of the year, because he makes the next purse bigger. A gold chain doesn't.|Nhớ ông huấn luyện viên chứ? Khoản đáng tiền nhất năm, vì ông làm trận sau có giá hơn. Dây chuyền vàng thì không.
q1||So if you were the boxer, what would you actually do?|Vậy nếu bạn là võ sĩ, bạn sẽ làm gì?
q2||One. Read the deductions before you sign, not after you bleed. Ask for a single page: every cut, who gets it, and whether it comes off the top or after expenses.|Một. Đọc các khoản trừ trước khi ký, đừng đợi đến lúc chảy máu. Đòi đúng một trang giấy: từng khoản cắt, ai nhận, và cắt từ trên đỉnh hay sau khi trừ chi phí.
q3|order|That last part is real money. 20% of $100,000 is $20,000. Pay the $15,000 camp first, and the same 20% is $17,000. One line in a contract, worth $3,000.|Ý cuối đó là tiền thật. 20% của 100.000 là 20.000. Trả 15.000 tiền trại tập trước, thì cũng 20% đó chỉ còn 17.000. Một dòng trong hợp đồng, đáng giá 3.000 đô.
q4||Two. The day the check clears, move the tax money somewhere you can't see it. It was never yours. It was just visiting.|Hai. Ngày séc về tài khoản, chuyển tiền thuế sang chỗ bạn không nhìn thấy. Nó chưa bao giờ là của bạn. Nó chỉ ghé chơi.
q5|week|Three. Pay yourself a wage. If the year is worth $39,500, live like a man who makes $760 a week. Because right now, that's who you are.|Ba. Tự trả lương cho mình. Nếu cả năm đáng 39.500 đô, hãy sống như người kiếm 760 đô một tuần. Vì lúc này, bạn chính là người đó.
q6||It isn't glamorous. But glamorous is how the jewelry store ends up in line with everybody else.|Chẳng hào nhoáng gì. Nhưng hào nhoáng chính là cách tiệm trang sức chen được vào hàng cùng mọi người.
q7||And yes, this is a cartoon, not tax advice.|Và vâng, đây là phim hoạt hình, không phải tư vấn thuế.
p6|purse|So the next time a headline says a fighter made $100,000, ask the only question that matters.|Nên lần tới tít báo nói một võ sĩ kiếm được 100.000 đô, hãy hỏi câu duy nhất quan trọng.
p7||How much of it did he meet?|Anh ấy được gặp bao nhiêu trong số đó?
e1||If you were his manager, what would you cut first? Tell me in the comments.|Nếu bạn là quản lý của anh, bạn sẽ cắt khoản nào trước? Kể mình nghe ở phần bình luận.
e2||Next time: the new law I just mentioned, who wins, and who should be nervous.|Lần tới: luật mới mình vừa nhắc, ai được lợi, và ai nên lo.
'''
PAUSE = dict(o2=.5, o4=.5, r3=.4, m6=.4, t4=.4, c3=.4, b2=.4, b5=.5, k7=.5, h1=.4, h2=.6, x6=.6, w3=.8, w4=.6, v3=.5, v7=.6, q3=.4, q7=.6, z6=.7, l3=.5, p2=.6, p5=.4, p7=1., e2=.8)
script = []
for r in S.strip().split('\n'):
    i, f, en, vi = r.split('|'); script.append(dict(id=i, en=en, vi=vi, facts=[x for x in f.split(',') if x], **({'pause': PAUSE[i]} if i in PAUSE else {})))
D = Path(__file__).parent; w = lambda n, o: (D / n).write_text(json.dumps(o, ensure_ascii=False, indent=1)); w('script.json', script); w('facts.json', FACTS)
print(len(script), 'câu,', sum(len(l['en'].split()) for l in script), 'từ')
