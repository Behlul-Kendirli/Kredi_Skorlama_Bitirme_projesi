::: {custom-style="KapakLogo"}
![](logo-000.png){width=1.45in}
:::

::: {custom-style="KapakUst"}
YILDIZ TEKNİK ÜNİVERSİTESİ

KİMYA-METALÜRJİ FAKÜLTESİ

MATEMATİK MÜHENDİSLİĞİ BÖLÜMÜ
:::

::: {custom-style="KapakTur"}
BİTİRME ÇALIŞMASI
:::

::: {custom-style="KapakBaslik"}
AÇIKLANABİLİR YAPAY ZEKÂ İLE KREDİ SKORLAMA MODELİ
:::

::: {custom-style="KapakBilgi"}
Tez Yöneticisi: Prof. Dr. Coşkun GÜLER
:::

::: {custom-style="KapakBilgi"}
22052053 Ahmet Behlül KENDİRLİ
:::

::: {custom-style="KapakYer"}
İstanbul, 2026
:::

[[PAGEBREAK]]

::: {custom-style="CopyrightBosluk"}
&nbsp;
:::

::: {custom-style="Copyright"}
© Bu tezin bütün hakları Yıldız Teknik Üniversitesi Matematik Mühendisliği Bölümü’ne aittir.
:::

[[SECTION:none]]

::: {custom-style="OnBaslik"}
İÇİNDEKİLER
:::

[[TOC]]

[[PAGEBREAK]]

# SEMBOL LİSTESİ

::: {custom-style="ListeSatiri"}
$\alpha$⇥Lojistik modelin sabit terimi

$\beta_j$⇥$j$. değişkenin lojistik regresyon katsayısı

$B,\ G$⇥Kötü (temerrüde düşen) ve iyi (ödeyen) müşterilerin toplam sayısı

$b_k,\ g_k$⇥$k$. aralıktaki kötü ve iyi müşteri sayısı

$\mathbb{E}[\cdot]$⇥Beklenen değer

$f(\mathbf{x})$⇥Modelin log-odds ölçeğindeki çıktısı

$\ell(\boldsymbol{\beta})$⇥Log-olabilirlik fonksiyonu

$M$⇥Açıklayıcı değişken sayısı

$N$⇥Değişken kümesi, $N=\{1,\dots,M\}$

$n$⇥Gözlem sayısı

$p$⇥Temerrüt olasılığı, $p = P(Y=1 \mid \mathbf{x})$

$S$⇥Değişken koalisyonu, $S \subseteq N$

$v(S)$⇥Koalisyonun değer fonksiyonu

$\mathbf{x}$⇥Başvuru sahibine ait değişken vektörü

$Y$⇥Hedef değişken (1: temerrüt, 0: ödeme)

$\mathbf{z}$⇥WoE dönüşümü uygulanmış değişken vektörü

$\lambda$⇥Düzenlileştirme katsayısı

$\pi_{\mathbf{x}}$⇥LIME yakınlık (komşuluk) çekirdeği

$\sigma(\cdot)$⇥Lojistik (sigmoid) fonksiyon

$\phi_i$⇥$i$. değişkenin Shapley (SHAP) değeri

$\phi_0$⇥SHAP taban değeri, $\mathbb{E}[f(\mathbf{x})]$
:::

[[PAGEBREAK]]

# KISALTMA LİSTESİ

::: {custom-style="ListeSatiri"}
AUC⇥Area Under the Curve (Eğri Altında Kalan Alan)

BDDK⇥Bankacılık Düzenleme ve Denetleme Kurumu

EÇO⇥En Çok Olabilirlik

GDPR⇥General Data Protection Regulation (Genel Veri Koruma Tüzüğü)

ICE⇥Individual Conditional Expectation (Bireysel Koşullu Beklenti)

IV⇥Information Value (Bilgi Değeri)

KS⇥Kolmogorov-Smirnov İstatistiği

KVKK⇥Kişisel Verilerin Korunması Kanunu

LIME⇥Local Interpretable Model-agnostic Explanations (Yerel Yorumlanabilir Modelden Bağımsız Açıklamalar)

LR⇥Lojistik Regresyon

PDO⇥Points to Double the Odds (Oranı İki Katına Çıkaran Puan)

PDP⇥Partial Dependence Plot (Kısmi Bağımlılık Grafiği)

ROC⇥Receiver Operating Characteristic (Alıcı İşletim Karakteristiği)

SHAP⇥SHapley Additive exPlanations (Shapley Toplamsal Açıklamaları)

WoE⇥Weight of Evidence (Kanıt Ağırlığı)

XAI⇥Explainable Artificial Intelligence (Açıklanabilir Yapay Zekâ)
:::

[[PAGEBREAK]]

# ŞEKİL LİSTESİ

[[LOF]]

[[PAGEBREAK]]

# TABLO LİSTESİ

[[LOT]]

[[PAGEBREAK]]

# ÖNSÖZ

Bu çalışma, Yıldız Teknik Üniversitesi Matematik Mühendisliği Bölümü Bitirme Çalışması kapsamında hazırlanmıştır. Çalışmada, bankacılıkta kredi başvurularının değerlendirilmesinde kullanılan skorlama modellerinin kararlarının nasıl açıklanabileceği ele alınmıştır.

Yapay zekâ yöntemleri kredi kararlarında giderek daha çok kullanılmaktadır. Ancak bir başvurunun neden reddedildiği sorusu, hem başvuru sahibi hem de düzenleyici kurumlar açısından cevaplanması zorunlu bir soru hâline gelmiştir. Bu soruya oyun kuramından gelen Shapley değerleri ile matematiksel olarak sağlam bir cevap verilebilmesi, konuyu seçmemdeki temel motivasyon olmuştur. Çalışmada kullanılan bütün kodlar ve sonuçlar, tekrar üretilebilmeleri için bir proje deposunda toplanmıştır.

Tez sürecinde bilgi ve deneyimlerini paylaşan, yönlendirmeleriyle çalışmanın tamamlanmasına katkı sağlayan tez yöneticim Prof. Dr. Coşkun Güler’e teşekkür ederim. Ayrıca öğrenim hayatım boyunca bana destek olan aileme teşekkürü bir borç bilirim.

::: {custom-style="ImzaSag"}
Ahmet Behlül Kendirli

İstanbul, 2026
:::

[[PAGEBREAK]]

# ÖZET

::: {custom-style="OzetBaslik"}
AÇIKLANABİLİR YAPAY ZEKÂ İLE KREDİ SKORLAMA MODELİ
:::

Bu çalışmada, bireysel kredi başvurularında temerrüt olasılığını tahmin eden bir kredi skorlama modeli geliştirilmiş ve modelin kararları açıklanabilir yapay zekâ yöntemleriyle yorumlanmıştır. Model olarak, bankacılık uygulamalarında yaygın biçimde kullanılan ve katsayıları doğrudan yorumlanabilen lojistik regresyon seçilmiştir.

Çalışmanın teorik bölümünde lojistik regresyonun en çok olabilirlik kestirimi, kanıt ağırlığı (WoE) dönüşümü, bilgi değeri (IV) ve kredi skor kartının ölçeklendirilmesi matematiksel olarak ele alınmıştır. Ardından oyun kuramındaki Shapley değerleri ve bu değerlere dayanan SHAP yöntemi, LIME yöntemi ve kısmi bağımlılık grafikleri incelenmiştir. Değişkenlerin bağımsız olduğu varsayımı altında, lojistik regresyon için SHAP değerlerinin kapalı formda $\phi_i = \beta_i (z_i - \mathbb{E}[z_i])$ biçiminde yazılabildiği ispatlanmış ve bu değerlerin skor kartı puanlarıyla doğrudan ilişkili olduğu gösterilmiştir.

Uygulama bölümünde 150.000 başvurudan oluşan Give Me Some Credit veri seti kullanılmıştır. Veri %70 eğitim ve %30 test kümesi olarak ayrılmış, eksik ve aykırı değerler düzeltilmiş ve WoE dönüşümlü lojistik regresyon modeli kurulmuştur. Bilgi değeri düşük ve katsayı işareti beklenenin tersine çıkan iki değişken elenmiş, kalan dokuz değişkenle bir skor kartı oluşturulmuştur. Model test kümesinde 0,858 AUC, 0,715 Gini ve 0,563 KS değerlerine ulaşmış, ham değişkenli lojistik regresyondan daha başarılı bulunmuştur.

Modelin global açıklamalarında temerrüt riskini en çok etkileyen değişkenin kredi kullanım oranı olduğu, bunu gecikme geçmişi ve yaşın izlediği görülmüştür. Reddedilen örnek bir başvuru için SHAP, skor kartı ret gerekçeleri ve LIME açıklamaları karşılaştırılmıştır. Kapalı formdaki SHAP değerleri, 512 koalisyonun tamamı üzerinden hesaplanan tam Shapley değerleriyle $10^{-15}$ mertebesinde uyuşmuştur. Sonuç olarak, yorumlanabilir bir model ile Shapley tabanlı açıklamaların birlikte kullanılmasının hem doğru hem de denetlenebilir kredi kararları için uygun bir çerçeve sunduğu sonucuna varılmıştır.

**Anahtar Kelimeler:** Kredi Skorlama, Açıklanabilir Yapay Zekâ, Lojistik Regresyon, Shapley Değerleri, SHAP, LIME, Kanıt Ağırlığı

[[PAGEBREAK]]

# ABSTRACT

::: {custom-style="OzetBaslik"}
CREDIT SCORING MODEL WITH EXPLAINABLE ARTIFICIAL INTELLIGENCE
:::

In this study, a credit scoring model that predicts the probability of default for consumer loan applications was developed, and the decisions of the model were interpreted with explainable artificial intelligence methods. Logistic regression, which is widely used in banking and whose coefficients can be interpreted directly, was chosen as the model.

In the theoretical part, maximum likelihood estimation of logistic regression, the weight of evidence (WoE) transformation, information value (IV) and the scaling of a credit scorecard were discussed mathematically. Shapley values from cooperative game theory, the SHAP method based on them, the LIME method and partial dependence plots were then examined. Under the assumption of independent features, it was proved that SHAP values of a logistic regression model have the closed form $\phi_i = \beta_i (z_i - \mathbb{E}[z_i])$, and that these values are directly related to scorecard points.

In the application, the Give Me Some Credit data set with 150,000 applications was used. The data were split into 70% training and 30% test sets, missing and extreme values were treated, and a WoE logistic regression model was built. Two variables with low information value or an unexpected coefficient sign were removed, and a scorecard was built with the remaining nine variables. On the test set the model reached an AUC of 0.858, a Gini coefficient of 0.715 and a KS statistic of 0.563, outperforming a logistic regression on raw variables.

The global explanations showed that revolving credit utilization is the most important driver of default risk, followed by past delinquencies and age. For a sample rejected application, the SHAP explanation, the scorecard reason codes and the LIME explanation were compared. The closed-form SHAP values agreed with the exact Shapley values computed over all 512 coalitions up to an error of order $10^{-15}$. It was concluded that combining an interpretable model with Shapley-based explanations provides an accurate and auditable framework for credit decisions.

**Keywords:** Credit Scoring, Explainable Artificial Intelligence, Logistic Regression, Shapley Values, SHAP, LIME, Weight of Evidence

[[SECTION:roman]]

# 1. GİRİŞ

Bir bankanın kredi başvurusunu kabul edip etmeyeceğine karar verirken cevaplaması gereken temel soru, başvuru sahibinin borcunu zamanında geri ödeyip ödemeyeceğidir. Kredi skorlama, bu soruyu geçmiş müşteri verilerinden öğrenilen istatistiksel bir modelle cevaplamayı amaçlar. Model, her başvuru için bir temerrüt olasılığı ya da bu olasılığa karşılık gelen bir puan üretir ve kredi kararı bu puana göre verilir.

İlk istatistiksel kredi skorlama çalışması, ayırma analizini taksitli tüketici kredilerine uygulayan Durand’ın çalışmasıdır [1]. Bilgisayarların yaygınlaşmasıyla skorlama, bireysel kredilerde standart bir uygulama hâline gelmiştir [2]. Hand ve Henley’in derlemesinde görüldüğü gibi bu alanda ayırma analizi, lojistik regresyon, karar ağaçları ve yapay sinir ağları gibi pek çok yöntem denenmiştir [3]. Basel II düzenlemesiyle birlikte bankaların içsel derecelendirme modelleriyle temerrüt olasılığı tahmin etmesi sermaye yeterliliği hesaplarının da bir parçası olmuştur [4].

## 1.1 Kara Kutu Sorunu ve Açıklanabilirlik

Son yıllarda topluluk öğrenmesi ve derin öğrenme yöntemlerinin kredi skorlamada kullanımı artmıştır. Lessmann ve arkadaşlarının 41 sınıflandırıcıyı karşılaştırdığı çalışmada bu yöntemlerin lojistik regresyona göre belirli bir doğruluk üstünlüğü sağladığı raporlanmıştır [5]. Ancak bu modellerin kararları, iç yapılarının karmaşıklığı nedeniyle insanlar tarafından kolayca anlaşılamaz. Bu tür modellere “kara kutu” modeller denir.

Kredi kararları insanların hayatını doğrudan etkilediği için kararın gerekçesinin bilinmesi önemlidir. Rudin, yüksek riskli kararlarda kara kutu modellerin sonradan açıklanmaya çalışılması yerine baştan yorumlanabilir modeller kullanılması gerektiğini savunmuştur [6]. Hukuki açıdan da benzer bir eğilim vardır. Avrupa Birliği Genel Veri Koruma Tüzüğü (GDPR), kişilerin yalnızca otomatik işlemeye dayanan kararlara karşı haklarını düzenlemiştir [7]. Bu düzenlemenin bir “açıklama hakkı” doğurduğu literatürde tartışılmıştır [8]. Türkiye’de 6698 sayılı Kişisel Verilerin Korunması Kanunu’nun 11. maddesi de kişiye, verilerinin münhasıran otomatik sistemlerle analiz edilmesi sonucunda aleyhine çıkan bir sonuca itiraz etme hakkı tanır [9]. Avrupa Birliği Yapay Zekâ Yasası ise kişilerin kredi değerliliğini değerlendiren sistemleri yüksek riskli sistemler arasında saymıştır [10].

Bu gelişmeler sonucunda, modellerin kararlarını insanların anlayabileceği biçimde sunmayı amaçlayan açıklanabilir yapay zekâ (XAI) alanı ortaya çıkmıştır [11]. XAI yöntemleri bir modelin genel davranışını (global açıklama) ya da tek bir kararını (yerel açıklama) açıklamaya odaklanır.

## 1.2 Konuyla İlgili Çalışmalar

Baesens ve arkadaşları sekiz gerçek kredi veri setinde çeşitli sınıflandırıcıları karşılaştırmış ve lojistik regresyonun karmaşık yöntemlere oldukça yakın başarım gösterdiğini bulmuştur [12]. Lundberg ve Lee, oyun kuramındaki Shapley değerlerini model açıklaması için uyarlayan SHAP yöntemini önermiş ve bu yöntemin belirli aksiyomları sağlayan tek toplamsal açıklama yöntemi olduğunu göstermiştir [13]. Ribeiro ve arkadaşları ise herhangi bir modelin tek bir tahminini, o tahminin çevresinde kurulan basit bir yerel modelle açıklayan LIME yöntemini geliştirmiştir [14]. Bussmann ve arkadaşları, Avrupa’daki küçük ve orta ölçekli işletmelerin kredi riskinde SHAP değerlerini kullanarak benzer risk profiline sahip firmaları gruplamışlardır [15].

Uygulamada bankaların çoğu hâlâ lojistik regresyona dayalı skor kartları kullanmaktadır. Bunun nedeni, skor kartlarının her değişkene ayrı bir puan vermesi sayesinde kolayca denetlenebilmesi ve ret gerekçelerinin doğrudan üretilebilmesidir [16]. Bu çalışmada bu iki çizgi birleştirilmiş, yorumlanabilir bir lojistik regresyon skor kartı XAI yöntemleriyle birlikte incelenmiştir.

## 1.3 Çalışmanın Amacı ve Kapsamı

Bu çalışmanın amacı, bir lojistik regresyon kredi skor kartı geliştirmek ve modelin kararlarını Shapley değerleri başta olmak üzere XAI yöntemleriyle açıklamaktır. Karmaşık bir model yerine lojistik regresyon bilinçli olarak tercih edilmiştir. Böylece açıklama yöntemlerinin ürettiği sonuçlar, modelin bilinen matematiksel yapısıyla karşılaştırılarak doğrulanabilmiştir.

Çalışma kapsamında şu konular incelenmiştir:

1. Lojistik regresyonun en çok olabilirlik kestirimi ve kanıt ağırlığı (WoE) dönüşümüyle ilişkisi,
2. Skor kartı ölçekleme yöntemi ve ret gerekçelerinin üretilmesi,
3. Shapley değerleri, SHAP ve LIME yöntemlerinin matematiksel temelleri,
4. Lojistik regresyon için SHAP değerlerinin kapalı formunun ispatı ve skor kartı puanlarıyla ilişkisi,
5. Give Me Some Credit veri seti üzerinde modelin kurulması, değerlendirilmesi ve açıklanması.

## 1.4 Tezin Düzeni

İkinci bölümde lojistik regresyon, WoE dönüşümü, skor kartı ve başarım ölçütleri anlatılmıştır. Üçüncü bölümde Shapley değerleri, SHAP, LIME ve kısmi bağımlılık grafikleri ele alınmış ve doğrusal modeller için SHAP değerlerinin kapalı formu türetilmiştir. Dördüncü bölümde uygulama ve sayısal sonuçlar verilmiştir. Beşinci bölümde ise sonuçlar değerlendirilmiş ve ileriye yönelik öneriler sunulmuştur.

# 2. LOJİSTİK REGRESYON VE KREDİ SKOR KARTI

Bu bölümde kredi skorlama problemi ikili sınıflandırma problemi olarak tanımlanmış, lojistik regresyon modeli ve parametrelerinin kestirimi açıklanmıştır. Ardından bankacılıkta skor kartı geliştirmede kullanılan WoE dönüşümü, bilgi değeri, skor ölçekleme ve model başarım ölçütleri verilmiştir.

## 2.1 Problemin Tanımı

Eğitim verisi $\{(\mathbf{x}_k, y_k)\}_{k=1}^{n}$ biçimindeki $n$ gözlemden oluşur. Burada $\mathbf{x}_k \in \mathbb{R}^M$, $k$. başvuru sahibinin $M$ değişkenden oluşan özellik vektörü, $y_k \in \{0,1\}$ ise hedef değişkendir. $y_k = 1$ müşterinin belirli bir süre içinde temerrüde düştüğünü (“kötü” müşteri), $y_k = 0$ ise borcunu ödediğini (“iyi” müşteri) gösterir. Amaç, yeni bir başvuru için

$$p(\mathbf{x}) = P(Y = 1 \mid \mathbf{X} = \mathbf{x})$$ (2.1)

temerrüt olasılığını tahmin etmektir. Kredi kararı, tahmin edilen olasılığın bir eşik değeriyle karşılaştırılmasıyla verilir.

## 2.2 Lojistik Regresyon Modeli

Lojistik regresyonda temerrüt olasılığı, değişkenlerin doğrusal bir bileşeninin lojistik (sigmoid) fonksiyondan geçirilmesiyle modellenir [17]:

$$p(\mathbf{x}) = \sigma(\eta) = \frac{1}{1 + e^{-\eta}}, \qquad \eta = \beta_0 + \sum_{j=1}^{M} \beta_j x_j$$ (2.2)

Sigmoid fonksiyonu Şekil 2.1’de görüldüğü gibi her reel sayıyı $(0,1)$ aralığına taşır. Bu nedenle çıktısı bir olasılık olarak yorumlanabilir.

::: {custom-style="SekilOrta"}
![](sigmoid.png){width=4.6in}
:::

::: {custom-style="SekilBasligi"}
Şekil 2.1 Lojistik (sigmoid) fonksiyon
:::

Eşitlik (2.2) tersine çevrildiğinde modelin, temerrüt oranının (odds) logaritmasında doğrusal olduğu görülür:

$$\ln \frac{p(\mathbf{x})}{1 - p(\mathbf{x})} = \beta_0 + \sum_{j=1}^{M} \beta_j x_j$$ (2.3)

Bu ifadenin sol tarafına log-odds ya da logit denir. Bir $x_j$ değişkeni bir birim arttığında diğer değişkenler sabitken log-odds $\beta_j$ kadar, oran ise $e^{\beta_j}$ katı değişir. $e^{\beta_j}$ büyüklüğüne odds oranı denir. Lojistik regresyonun yorumlanabilir bir model sayılmasının nedeni, her katsayının bu şekilde doğrudan bir anlam taşımasıdır.

## 2.3 En Çok Olabilirlik Kestirimi

Gözlemler birbirinden bağımsız kabul edildiğinde $\boldsymbol{\beta} = (\beta_0, \beta_1, \dots, \beta_M)^T$ parametre vektörünün olabilirlik fonksiyonu Bernoulli dağılımından elde edilir. Bu fonksiyonun logaritması alınarak log-olabilirlik fonksiyonu yazılır:

$$\ell(\boldsymbol{\beta}) = \sum_{k=1}^{n} \left[ y_k \ln p_k + (1 - y_k) \ln (1 - p_k) \right], \qquad p_k = \sigma(\boldsymbol{\beta}^T \tilde{\mathbf{x}}_k)$$ (2.4)

Burada $\tilde{\mathbf{x}}_k = (1, \mathbf{x}_k^T)^T$ sabit terim için 1 eklenmiş vektördür. Sigmoid fonksiyonun türevi $\sigma'(\eta) = \sigma(\eta)(1 - \sigma(\eta))$ olduğundan gradyan ve Hessian matrisi şöyle bulunur:

$$\nabla \ell(\boldsymbol{\beta}) = \sum_{k=1}^{n} (y_k - p_k)\, \tilde{\mathbf{x}}_k = \tilde{X}^T (\mathbf{y} - \mathbf{p})$$ (2.5)

$$\nabla^2 \ell(\boldsymbol{\beta}) = -\sum_{k=1}^{n} p_k (1 - p_k)\, \tilde{\mathbf{x}}_k \tilde{\mathbf{x}}_k^T = -\tilde{X}^T W \tilde{X}$$ (2.6)

Burada $W = \operatorname{diag}(p_k(1-p_k))$ köşegen bir matristir. $W$ matrisinin köşegen elemanları pozitif olduğundan $\tilde{X}^T W \tilde{X}$ pozitif yarı tanımlıdır. Dolayısıyla $\ell(\boldsymbol{\beta})$ içbükey bir fonksiyondur ve yerel maksimumu aynı zamanda global maksimumdur. $\nabla \ell = 0$ denkleminin kapalı çözümü olmadığından parametreler Newton-Raphson yöntemiyle iteratif olarak bulunur:

$$\boldsymbol{\beta}^{(t+1)} = \boldsymbol{\beta}^{(t)} + (\tilde{X}^T W \tilde{X})^{-1} \tilde{X}^T (\mathbf{y} - \mathbf{p})$$ (2.7)

Bu iterasyon her adımda ağırlıklı bir en küçük kareler problemi çözdüğü için yinelemeli ağırlıklı en küçük kareler (IRLS) olarak da bilinir [18].

Değişkenler arasında yüksek korelasyon bulunduğunda kestirimler kararsızlaşabilir. Bu durumu önlemek için log-olabilirliğe L2 ceza terimi eklenir:

$$\hat{\boldsymbol{\beta}} = \arg\max_{\boldsymbol{\beta}} \left[ \ell(\boldsymbol{\beta}) - \frac{\lambda}{2} \sum_{j=1}^{M} \beta_j^2 \right]$$ (2.8)

scikit-learn kütüphanesinde ceza katsayısı $C = 1/\lambda$ biçiminde verilir. $C$ küçüldükçe katsayılar sıfıra doğru daha çok büzülür.

## 2.4 Kanıt Ağırlığı ve Bilgi Değeri

Kredi skor kartlarında sürekli değişkenler genellikle doğrudan modele konmaz. Önce aralıklara bölünür, sonra her aralığa kanıt ağırlığı (WoE) adı verilen bir değer atanır [16]. $B$ ve $G$ toplam kötü ve iyi müşteri sayısı, $b_k$ ve $g_k$ ise $k$. aralıktaki kötü ve iyi müşteri sayısı olmak üzere:

$$\mathrm{WoE}_k = \ln \left( \frac{g_k / G}{b_k / B} \right)$$ (2.9)

WoE pozitifse aralıktaki müşteriler ortalamadan daha az riskli, negatifse daha risklidir. Bir değişkenin temerrütü ayırt etme gücü bilgi değeri (IV) ile ölçülür:

$$\mathrm{IV} = \sum_{k} \left( \frac{g_k}{G} - \frac{b_k}{B} \right) \mathrm{WoE}_k$$ (2.10)

Toplamdaki her terim negatif olmayan bir sayıdır, çünkü fark ile logaritma her zaman aynı işaretlidir. IV aslında iyi ve kötü müşterilerin aralıklar üzerindeki dağılımları arasındaki simetrik Kullback-Leibler uzaklığıdır. Uygulamada kullanılan yorum aralıkları Tablo 2.1’de verilmiştir.

::: {custom-style="TabloBasligi"}
Tablo 2.1 Bilgi değeri için yaygın yorum aralıkları [16]
:::

| IV aralığı | Ayırt etme gücü |
|:--|:--|
| IV < 0,02 | Yok denecek kadar az |
| 0,02 ≤ IV < 0,1 | Zayıf |
| 0,1 ≤ IV < 0,3 | Orta |
| IV ≥ 0,3 | Güçlü |

WoE dönüşümü ile lojistik regresyon arasında doğal bir ilişki vardır. Bayes kuralından, $k$. aralıktaki bir müşterinin log-odds değeri

$$\ln \frac{P(Y=1 \mid k)}{P(Y=0 \mid k)} = \ln \frac{B}{G} + \ln \frac{b_k/B}{g_k/G} = \ln \frac{B}{G} - \mathrm{WoE}_k$$ (2.11)

olarak yazılır. Yani tek değişkenli bir modelde WoE değeri log-odds ile tam olarak doğrusal ilişkilidir ve $\beta = -1$, $\beta_0 = \ln(B/G)$ çözümü bu durumu birebir verir. Birden fazla değişken kullanıldığında ise katsayılar, değişkenler arasındaki ortak bilgiye göre bu değerden uzaklaşır. WoE ile kodlanmış bir değişkenin katsayısının beklenen işareti bu nedenle negatiftir. Pozitif çıkan bir katsayı genellikle değişkenler arası bir etkileşimin ya da çoklu doğrusallığın işaretidir.

## 2.5 Skor Kartının Ölçeklendirilmesi

Bankalar, temerrüt olasılığı yerine genellikle belirli bir aralıkta tam sayıya yakın değerler alan bir puan kullanır. Puan, iyi müşteri oranının logaritmasının doğrusal bir fonksiyonu olarak tanımlanır [16]:

$$\mathrm{Skor} = \mathrm{Ofset} + \mathrm{Faktör} \cdot \ln(\mathrm{odds}_{iyi}) = \mathrm{Ofset} - \mathrm{Faktör} \cdot f(\mathbf{x})$$ (2.12)

Burada $f(\mathbf{x})$, Eşitlik (2.3)’teki temerrüt log-odds değeridir. Faktör ve ofset iki koşuldan belirlenir: belirli bir taban skorun ($S_0$) belirli bir taban orana ($O_0$) karşılık gelmesi ve oranın iki katına çıkması için gereken puan farkının PDO olması. Bu koşullardan

$$\mathrm{Faktör} = \frac{\mathrm{PDO}}{\ln 2}, \qquad \mathrm{Ofset} = S_0 - \mathrm{Faktör} \cdot \ln O_0$$ (2.13)

elde edilir. WoE ile kurulan modelde $f(\mathbf{x}) = \alpha + \sum_{j} \beta_j z_j$ olduğundan ($z_j$, $j$. değişkenin WoE değeridir), skor her değişkene ait puanların toplamına ayrışır:

$$\mathrm{Skor} = \sum_{j=1}^{M} \left[ -\mathrm{Faktör} \cdot \beta_j z_j + \frac{\mathrm{Ofset} - \mathrm{Faktör} \cdot \alpha}{M} \right]$$ (2.14)

Böylece her değişkenin her aralığı için sabit bir puan tablosu oluşur. Başvuru sahibinin puanı, ilgili aralıkların puanları toplanarak bulunur. Bir başvurunun ret gerekçeleri ise her değişkende alınabilecek en yüksek puan ile başvurunun aldığı puan arasındaki farka göre sıralanarak elde edilir.

## 2.6 Başarım Ölçütleri

Kredi skorlama modelleri hem ayırt etme gücüne hem de olasılık tahminlerinin doğruluğuna göre değerlendirilir. Bir eşik değeri seçildiğinde tahminler Tablo 2.2’deki karışıklık matrisinde özetlenir.

::: {custom-style="TabloBasligi"}
Tablo 2.2 Karışıklık matrisi
:::

| | Tahmin: temerrüt | Tahmin: ödeme |
|:--|:--:|:--:|
| Gerçek: temerrüt ($y=1$) | Doğru pozitif (TP) | Yanlış negatif (FN) |
| Gerçek: ödeme ($y=0$) | Yanlış pozitif (FP) | Doğru negatif (TN) |

Duyarlılık $\mathrm{TP}/(\mathrm{TP}+\mathrm{FN})$ temerrüde düşen, özgüllük $\mathrm{TN}/(\mathrm{TN}+\mathrm{FP})$ ise ödeyen müşterilerin ne kadarının doğru tanındığını gösterir. Bu çalışmada eşik değeri, ikisinin toplamını en büyük yapan Youden J istatistiğiyle seçilmiştir [19]. Eşik değeri değiştirildikçe duyarlılık ile yanlış pozitif oranı arasında çizilen eğriye ROC eğrisi, bu eğrinin altında kalan alana AUC denir [20]. AUC, rastgele seçilen bir kötü müşterinin rastgele seçilen bir iyi müşteriden daha yüksek risk puanı alma olasılığına eşittir:

$$\mathrm{AUC} = P\left(\hat{p}(\mathbf{X}_1) > \hat{p}(\mathbf{X}_0)\right), \qquad \mathrm{Gini} = 2\,\mathrm{AUC} - 1$$ (2.15)

Kolmogorov-Smirnov (KS) istatistiği, iyi ve kötü müşterilerin skor dağılım fonksiyonları arasındaki en büyük farktır:

$$\mathrm{KS} = \max_{t} \left| F_1(t) - F_0(t) \right|$$ (2.16)

Olasılık tahminlerinin doğruluğu ise Brier skoruyla ölçülür [21]:

$$\mathrm{BS} = \frac{1}{n} \sum_{k=1}^{n} (\hat{p}_k - y_k)^2$$ (2.17)

# 3. AÇIKLANABİLİR YAPAY ZEKÂ YÖNTEMLERİ

Bu bölümde model açıklama yöntemleri sınıflandırılmış, ardından Shapley değerleri ve SHAP yöntemi matematiksel olarak incelenmiştir. Lojistik regresyon için SHAP değerlerinin kapalı formu ispatlanmış ve skor kartı puanlarıyla ilişkisi gösterilmiştir. Bölümün sonunda LIME ve kısmi bağımlılık grafikleri anlatılmıştır.

## 3.1 Temel Kavramlar

Açıklama yöntemleri birkaç ölçüte göre sınıflandırılır [22]. Lojistik regresyon veya küçük karar ağaçları gibi yapısı gereği anlaşılabilen modellere içsel olarak yorumlanabilir modeller denir. Model eğitildikten sonra çıktılarına bakılarak açıklama üreten yöntemler ise sonradan (post-hoc) yöntemlerdir. Bir yöntem modelin iç yapısını kullanmıyor ve yalnızca girdi-çıktı ilişkisine bakıyorsa modelden bağımsızdır. Ayrıca açıklama, modelin bütün veri üzerindeki davranışını anlatıyorsa global, tek bir tahmini anlatıyorsa yereldir. Doshi-Velez ve Kim, yorumlanabilirliğin ölçülebilir bir kavram olarak tanımlanması gerektiğini vurgulamıştır [23]. Bu çalışmada kullanılan yöntemlerin özellikleri Tablo 3.1’de karşılaştırılmıştır.

::: {custom-style="TabloBasligi"}
Tablo 3.1 Çalışmada kullanılan açıklama yöntemlerinin özellikleri
:::

| Yöntem | Kapsam | Modelden bağımsız | Matematiksel temel |
|:--|:--|:--:|:--|
| Katsayılar / odds oranı | Global | Hayır | Doğrusal model yapısı |
| Skor kartı ret gerekçeleri | Yerel | Hayır | Puan ayrışımı |
| SHAP | Yerel ve global | Evet | Shapley değeri (oyun kuramı) |
| LIME | Yerel | Evet | Ağırlıklı yerel doğrusal model |
| PDP / ICE | Global | Evet | Kısmi bağımlılık fonksiyonu |

## 3.2 Shapley Değerleri

Shapley değeri, işbirlikçi oyun kuramında bir oyunun toplam kazancını oyuncular arasında adil biçimde paylaştırmak için tanımlanmıştır [24]. $N = \{1, \dots, M\}$ oyuncu kümesi ve her $S \subseteq N$ koalisyonuna bir kazanç atayan $v: 2^N \to \mathbb{R}$, $v(\varnothing) = 0$ değer fonksiyonu verilsin. $i$. oyuncunun Shapley değeri

$$\phi_i(v) = \sum_{S \subseteq N,\ i \notin S} \frac{|S|!\,(M - |S| - 1)!}{M!} \left[ v(S \cup \{i\}) - v(S) \right]$$ (3.1)

olarak tanımlanır. Köşeli parantez içindeki ifade, $i$. oyuncunun $S$ koalisyonuna katılınca sağladığı marjinal katkıdır. Ağırlık katsayısı ise oyuncuların rastgele bir sırayla geldiği düşünüldüğünde, $i$’den önce tam olarak $S$ kümesindeki oyuncuların gelme olasılığıdır. Dolayısıyla Shapley değeri, bütün $M!$ sıralama üzerinden alınan ortalama marjinal katkıdır.

Shapley, bu değerin aşağıdaki dört aksiyomu sağlayan tek paylaştırma kuralı olduğunu göstermiştir [24]:

1. **Verimlilik:** $\sum_{i \in N} \phi_i = v(N) - v(\varnothing)$. Toplam kazancın tamamı paylaştırılır.
2. **Simetri:** Her $S$ için $v(S \cup \{i\}) = v(S \cup \{j\})$ ise $\phi_i = \phi_j$ olur.
3. **Kukla oyuncu:** Her $S$ için $v(S \cup \{i\}) = v(S)$ ise $\phi_i = 0$ olur.
4. **Toplamsallık:** İki oyun için $\phi_i(v + w) = \phi_i(v) + \phi_i(w)$ eşitliği sağlanır.

## 3.3 SHAP Yöntemi

Lundberg ve Lee, model açıklamasını bir oyun olarak ele almıştır [13]. Bu oyunda oyuncular değişkenler, kazanç ise modelin açıklanmak istenen tahminidir. Açıklama, aşağıdaki toplamsal biçimde aranır:

$$f(\mathbf{x}) = \phi_0 + \sum_{i=1}^{M} \phi_i$$ (3.2)

Burada $\phi_0$ modelin ortalama çıktısı, $\phi_i$ ise $i$. değişkenin tahmini ortalamadan uzaklaştırma miktarıdır. Bir koalisyonun değeri için, koalisyondaki değişkenler başvurunun gerçek değerinde sabit tutulup diğer değişkenler veri dağılımından çekildiğinde modelin beklenen çıktısı kullanılır:

$$v(S) = \mathbb{E}_{\mathbf{X}_{\bar{S}}} \left[ f(\mathbf{x}_S, \mathbf{X}_{\bar{S}}) \right]$$ (3.3)

Bu tanıma girişimsel (interventional) değer fonksiyonu denir. Değişkenler arasındaki bağımlılığı hesaba katan koşullu beklenti tanımı da mümkündür, ancak hesaplanması çok daha zordur [25]. Lundberg ve Lee, yerel doğruluk, eksiklik ve tutarlılık özelliklerini sağlayan tek toplamsal açıklamanın Shapley değerleri olduğunu ispatlamıştır [13]. Eşitlik (3.1)’deki toplam $2^{M-1}$ terim içerdiğinden genel modellerde hesaplama maliyeti değişken sayısıyla üstel olarak artar. Bu nedenle ağaç modelleri için polinom zamanlı TreeSHAP [26], genel modeller için ise örneklemeye dayalı KernelSHAP algoritmaları geliştirilmiştir.

## 3.4 Lojistik Regresyon için SHAP Değerlerinin Kapalı Formu

Lojistik regresyonun log-odds çıktısı doğrusal olduğu için Shapley değerleri üstel bir toplam gerektirmeden kapalı formda hesaplanabilir. Bu sonuç aşağıdaki önermeyle verilmiştir.

**Önerme 3.1.** $f(\mathbf{z}) = \alpha + \sum_{j=1}^{M} \beta_j z_j$ doğrusal bir model ve $v(S)$ Eşitlik (3.3)’teki girişimsel değer fonksiyonu olsun. Bu durumda her $i$ için

$$\phi_i = \beta_i \left( z_i - \mathbb{E}[Z_i] \right), \qquad \phi_0 = \alpha + \sum_{j=1}^{M} \beta_j\, \mathbb{E}[Z_j]$$ (3.4)

olur.

**İspat.** Beklenen değerin doğrusallığından herhangi bir $S$ koalisyonu için

$$v(S) = \alpha + \sum_{j \in S} \beta_j z_j + \sum_{j \notin S} \beta_j\, \mathbb{E}[Z_j]$$ (3.5)

yazılır. $i \notin S$ olmak üzere $i$. değişkenin $S$ koalisyonuna marjinal katkısı

$$v(S \cup \{i\}) - v(S) = \beta_i z_i - \beta_i\, \mathbb{E}[Z_i] = \beta_i (z_i - \mathbb{E}[Z_i])$$ (3.6)

olur. Bu katkı $S$’ye bağlı değildir. Eşitlik (3.1)’deki ağırlıklar, $i$’den önce gelen oyuncu sayısının $0, 1, \dots, M-1$ değerlerini eşit olasılıkla aldığı bir olasılık dağılımı oluşturduğundan toplamları 1’dir:

$$\sum_{s=0}^{M-1} \binom{M-1}{s} \frac{s!\,(M-s-1)!}{M!} = \sum_{s=0}^{M-1} \frac{1}{M} = 1$$ (3.7)

Sabit bir katkının ağırlıklı ortalaması kendisine eşit olduğundan $\phi_i = \beta_i(z_i - \mathbb{E}[Z_i])$ bulunur. $\phi_0 = v(\varnothing)$ olduğundan ikinci eşitlik de doğrudan (3.5)’ten elde edilir. $\blacksquare$

Bu sonuç, değişkenlerin bağımsız kabul edildiği girişimsel tanım için geçerlidir. Önermeden şu yorum çıkar: bir değişkenin katkısı, katsayısı ile başvurunun o değişkende ortalamadan ne kadar uzak olduğunun çarpımıdır. Katsayısı büyük olsa bile ortalamaya yakın değer alan bir değişken kararı fazla etkilemez.

## 3.5 SHAP Değerleri ile Skor Kartı Puanları Arasındaki İlişki

Eşitlik (2.12) ve (3.2) birlikte kullanıldığında bir başvurunun skoru

$$\mathrm{Skor}(\mathbf{x}) = \underbrace{\left(\mathrm{Ofset} - \mathrm{Faktör} \cdot \phi_0\right)}_{\text{taban skor}} - \mathrm{Faktör} \sum_{i=1}^{M} \phi_i$$ (3.8)

biçiminde yazılır. Buna göre her SHAP değeri $-\mathrm{Faktör} \cdot \phi_i$ kadar puana karşılık gelir. SHAP açıklaması, başvurunun skorunun ortalama bir başvurunun skorundan hangi değişkenler yüzünden ne kadar saptığını puan cinsinden verir.

Skor kartındaki ret gerekçeleri ise farklı bir referans noktası kullanır. Ret gerekçesi, her değişkende alınabilecek en yüksek puana göre kaybedilen puandır. Ortalama yerine en iyi değer referans alındığı için iki yöntemin sıralamaları farklı çıkabilir. Bu fark Bölüm 4.8’de sayısal bir örnek üzerinde incelenmiştir.

## 3.6 LIME Yöntemi

LIME, açıklanmak istenen $\mathbf{x}$ noktasının çevresinde karmaşık $f$ modelini basit bir $g$ modeliyle yaklaşık olarak temsil eder [14]. Açıklama aşağıdaki optimizasyon probleminin çözümüdür:

$$\xi(\mathbf{x}) = \arg\min_{g \in G} \; \mathcal{L}(f, g, \pi_{\mathbf{x}}) + \Omega(g)$$ (3.9)

Burada $G$ açıklanabilir modeller sınıfı (genellikle seyrek doğrusal modeller), $\Omega(g)$ modelin karmaşıklığını cezalandıran terim ve $\pi_{\mathbf{x}}$ yakınlık çekirdeğidir. Kayıp fonksiyonu, $\mathbf{x}$ çevresinde üretilen $\mathbf{z}'$ örnekleri üzerinde ağırlıklı karesel hatadır:

$$\mathcal{L}(f, g, \pi_{\mathbf{x}}) = \sum_{\mathbf{z}'} \pi_{\mathbf{x}}(\mathbf{z}') \left( f(\mathbf{z}') - g(\mathbf{z}') \right)^2, \qquad \pi_{\mathbf{x}}(\mathbf{z}') = \exp\left( -\frac{D(\mathbf{x}, \mathbf{z}')^2}{\sigma^2} \right)$$ (3.10)

Tablo verilerinde sürekli değişkenler genellikle çeyreklere bölünür. Bu durumda LIME ağırlıkları “Kredi kullanım oranı > 0,56” gibi koşullar için verilir. LIME’ın en önemli avantajı her modele uygulanabilmesidir. Ancak açıklama rastgele örneklemeye, çekirdek genişliğine ve ayrıklaştırma biçimine bağlıdır. Bu nedenle aynı başvuru için farklı çalıştırmalarda farklı açıklamalar elde edilebilir [27].

## 3.7 Kısmi Bağımlılık ve Bireysel Koşullu Beklenti Grafikleri

Kısmi bağımlılık fonksiyonu, bir $x_S$ değişkeninin modelin ortalama tahminine etkisini gösterir [28]:

$$\hat{f}_S(x_S) = \frac{1}{n} \sum_{k=1}^{n} f\left(x_S, \mathbf{x}_{\bar{S}}^{(k)}\right)$$ (3.11)

Yani değişkene sabit bir değer verilip veri setindeki bütün gözlemler için tahmin yapılır ve tahminlerin ortalaması alınır. Bu ortalamanın içindeki her bir eğriye bireysel koşullu beklenti (ICE) eğrisi denir [29]. ICE eğrileri, ortalamada gizlenen bireysel farklılıkları görünür kılar.

# 4. UYGULAMA

Bu bölümde ikinci ve üçüncü bölümlerde anlatılan yöntemler gerçek bir kredi veri setine uygulanmıştır. Önce veri seti tanıtılmış ve ön işleme adımları açıklanmıştır. Ardından WoE dönüşümlü lojistik regresyon modeli kurulmuş, skor kartı oluşturulmuş ve modelin kararları global ve yerel düzeyde açıklanmıştır. Bölümün sonunda açıklamaların doğruluğu sayısal olarak sınanmıştır. Bütün hesaplamalar Python dilinde yapılmış; scikit-learn [30], statsmodels [31], shap ve lime kütüphaneleri kullanılmıştır. Kodlar, sonuçlar ve skor kartının tamamı Ek A’da tanıtılan proje deposunda yer almaktadır.

## 4.1 Veri Seti

Uygulamada Kaggle platformunda yayımlanan Give Me Some Credit veri setinin eğitim dosyası kullanılmıştır [32]. Veri setinde 150.000 bireysel kredi müşterisi ve 10 açıklayıcı değişken bulunmaktadır. Hedef değişken, müşterinin sonraki iki yıl içinde 90 gün veya daha uzun süreli bir gecikme yaşayıp yaşamadığını gösterir. Yarışmanın test dosyasında hedef değişken bulunmadığından model başarımı bu dosyayla ölçülememiştir. Bu nedenle eğitim dosyası, temerrüt oranı korunacak biçimde katmanlı olarak %70 eğitim ve %30 test kümesine ayrılmıştır. Değişkenler Tablo 4.1’de verilmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.1 Veri setindeki değişkenler
:::

| Değişken | Açıklama |
|:--|:--|
| Kredi kullanım oranı | Kredi kartı ve teminatsız kredi bakiyelerinin toplam limite oranı |
| Yaş | Başvuru sahibinin yaşı |
| 30-59 gün gecikme | Son iki yılda 30-59 gün gecikme sayısı |
| 60-89 gün gecikme | Son iki yılda 60-89 gün gecikme sayısı |
| 90+ gün gecikme | 90 gün ve üzeri gecikme sayısı |
| Borç oranı | Aylık borç ödemeleri ve yaşam giderlerinin aylık gelire oranı |
| Aylık gelir | Aylık gelir (ABD doları) |
| Açık kredi sayısı | Açık kredi ve kredi kartı sayısı |
| Gayrimenkul kredisi | Konut kredisi ve gayrimenkul teminatlı kredi sayısı |
| Bakmakla yükümlü kişi | Hane halkında bakmakla yükümlü olunan kişi sayısı |
| Hedef ($Y$) | 1: iki yıl içinde ciddi gecikme (temerrüt), 0: gecikme yok |

Veri setinde temerrüt oranı %6,68’dir, yani her 15 müşteriden yaklaşık biri temerrüde düşmüştür. Bu dengesizlik, doğruluk oranı yerine AUC ve KS gibi sıralamaya dayalı ölçütlerin kullanılmasını gerektirmektedir. Ham verideki kalite sorunları Tablo 4.2’de özetlenmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.2 Ham verideki eksik ve aykırı değerler
:::

| Sorun | Kayıt sayısı | Oran |
|:--|--:|--:|
| Aylık gelir eksik | 29.731 | %19,82 |
| Bakmakla yükümlü kişi eksik | 3.924 | %2,62 |
| Gecikme sayılarında 96 ve 98 kodları | 269 | %0,18 |
| Kredi kullanım oranı > 1 | 3.321 | %2,21 |
| Yaş = 0 | 1 | %0,00 |

## 4.2 Veri Ön İşleme

Ön işleme adımlarında kullanılan bütün değerler yalnızca eğitim kümesinden hesaplanmış ve test kümesine aynen uygulanmıştır. Böylece test kümesindeki bilginin modele sızması önlenmiştir. Yapılan işlemler şunlardır:

1. Yaşı 0 olan tek kayıt veri hatası kabul edilerek çıkarılmıştır.
2. Eksik aylık gelir değerlerine eğitim kümesinin medyanı (5.400) atanmış ve gelirin eksik olup olmadığını gösteren “Gelir bilgisi yok” göstergesi eklenmiştir.
3. Bakmakla yükümlü kişi sayısı eksik olan kayıtlara 0 atanmıştır.
4. Kredi kullanım oranı, borç oranı ve aylık gelir, eğitim kümesindeki %99’luk dilim değerinde kırpılmıştır.
5. Gecikme sayılarındaki 96 ve 98 değerleri gerçek bir sayıyı değil özel bir durumu gösteren kodlardır. Bu kayıtların temerrüt oranı %54,6 gibi çok yüksek bir değer olduğu için silinmemiş, en yüksek gecikme grubunda kalacak biçimde 10 değerine çekilmiştir.

Ön işleme sonrası eğitim kümesinde 104.999, test kümesinde 45.000 kayıt yer almıştır. Her iki kümede de temerrüt oranı %6,68’dir. Eğitim kümesinin tanımlayıcı istatistikleri Tablo 4.3’te verilmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.3 Eğitim kümesinin tanımlayıcı istatistikleri (ön işleme sonrası)
:::

| Değişken | Ortalama | Std. sapma | Medyan | Min | Maks |
|:--|--:|--:|--:|--:|--:|
| Kredi kullanım oranı | 0,321 | 0,352 | 0,154 | 0 | 1,093 |
| Yaş | 52,30 | 14,76 | 52 | 21 | 109 |
| 30-59 gün gecikme | 0,264 | 0,809 | 0 | 0 | 13 |
| 60-89 gün gecikme | 0,083 | 0,531 | 0 | 0 | 11 |
| 90+ gün gecikme | 0,109 | 0,640 | 0 | 0 | 17 |
| Borç oranı | 315,97 | 906,65 | 0,368 | 0 | 4983 |
| Aylık gelir | 6163 | 3916 | 5400 | 0 | 25000 |
| Açık kredi sayısı | 8,47 | 5,15 | 8 | 0 | 58 |
| Gayrimenkul kredisi | 1,02 | 1,14 | 1 | 0 | 54 |
| Bakmakla yükümlü kişi | 0,74 | 1,11 | 0 | 0 | 13 |
| Gelir bilgisi yok | 0,197 | 0,398 | 0 | 0 | 1 |

Borç oranının ortalamasının medyandan çok büyük olması dikkat çekicidir. İnceleme sonucunda, gelir bilgisi eksik olan müşterilerde borç oranı sütununa oran yerine doğrudan borç tutarının yazıldığı görülmüştür. Ham veride gelir bilgisi eksik olan kayıtların %92,8’inde borç oranı 3,6’nın üzerindeyken bu oran gelir bilgisi olan kayıtlarda yalnızca %2,1’dir. Bu durum WoE dönüşümünde ayrı bir aralık olarak kendini göstermektedir.

## 4.3 WoE Dönüşümü ve Bilgi Değerleri

Sürekli değişkenler eğitim kümesinde ondalık dilimlere, gecikme ve kişi sayısı gibi kesikli değişkenler ise anlamlı gruplara (0, 1, 2, 3 ve üzeri gibi) ayrılmıştır. Her aralık için Eşitlik (2.9) ile WoE değeri hesaplanmıştır. Boş bir aralıkta logaritmanın tanımsız olmaması için sayımlara 0,5 eklenmiştir. Kredi kullanım oranı için elde edilen değerler Tablo 4.4’te ve Şekil 4.1’de verilmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.4 Kredi kullanım oranı aralıklarında temerrüt oranı ve WoE değerleri
:::

| Aralık | Kayıt sayısı | Temerrüt oranı | WoE |
|:--|--:|--:|--:|
| 0 – 0,003 | 10.500 | %2,47 | 1,040 |
| 0,003 – 0,019 | 10.500 | %1,40 | 1,616 |
| 0,019 – 0,043 | 10.500 | %1,47 | 1,569 |
| 0,043 – 0,083 | 10.500 | %1,99 | 1,259 |
| 0,083 – 0,154 | 10.500 | %2,31 | 1,105 |
| 0,154 – 0,273 | 10.499 | %3,28 | 0,748 |
| 0,273 – 0,445 | 10.500 | %5,24 | 0,259 |
| 0,445 – 0,700 | 10.500 | %9,03 | −0,326 |
| 0,700 – 0,981 | 10.500 | %16,46 | −1,011 |
| > 0,981 | 10.500 | %23,20 | −1,439 |

::: {custom-style="SekilOrta"}
![](woe_util.png){width=4.8in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.1 Kredi kullanım oranına göre temerrüt oranı (sütunlar) ve WoE değerleri (çizgi)
:::

Kredi kullanım oranı arttıkça temerrüt oranının %1,4’ten %23,2’ye çıktığı görülmektedir. İlginç bir ayrıntı olarak, kullanım oranı neredeyse sıfır olan ilk aralığın riski ikinci aralıktan daha yüksektir. Bu müşterilerin önemli bir kısmının kredi geçmişi çok kısa olan kişiler olduğu düşünülmektedir. Bütün değişkenlerin bilgi değerleri Şekil 4.2’de gösterilmiştir.

::: {custom-style="SekilOrta"}
![](iv.png){width=4.4in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.2 Değişkenlerin bilgi değerleri (kesikli çizgiler 0,02, 0,1 ve 0,3 sınırlarıdır)
:::

Kredi kullanım oranı (IV = 1,108), 90+ gün gecikme (0,886), 30-59 gün gecikme (0,736) ve 60-89 gün gecikme (0,600) güçlü değişkenlerdir. Yaş (0,241) orta düzeyde, borç oranı, aylık gelir, açık kredi sayısı, gayrimenkul kredisi ve bakmakla yükümlü kişi sayısı ise zayıf düzeyde ayırt etme gücüne sahiptir. “Gelir bilgisi yok” göstergesinin bilgi değeri 0,010’dur ve Tablo 2.1’e göre ayırt etme gücü yok denecek kadar azdır.

## 4.4 Modelin Kurulması ve Değişken Seçimi

İki lojistik regresyon modeli kurulmuştur. Karşılaştırma amacıyla kurulan ilk modelde aylık gelir ve borç oranına logaritmik dönüşüm uygulanmış, bütün değişkenler standartlaştırılmıştır. Bu model “ham değişkenli LR” olarak adlandırılmıştır. Ana model ise değişkenlerin WoE değerleriyle kurulan “WoE-LR” modelidir. Her iki modelde L2 ceza katsayısı, $C \in \{0{,}001;\ 0{,}01;\ 0{,}1;\ 1;\ 10\}$ değerleri arasından 5 katlı çapraz doğrulamadaki ortalama AUC değerine göre seçilmiştir. Ham değişkenli model için $C = 0{,}001$, WoE-LR için $C = 0{,}1$ seçilmiştir.

On bir değişkenin tamamıyla kurulan WoE-LR modelinde iki sorun görülmüştür. “Gelir bilgisi yok” değişkeninin IV değeri 0,02’nin altındadır. “Açık kredi sayısı” değişkeninin katsayısı ise 0,111 ile pozitif çıkmıştır. Bölüm 2.4’te açıklandığı gibi WoE katsayılarının negatif olması beklenir. Pozitif katsayı, bu değişkenin riski azaltan aralıklarının modelde riski artırıcı yönde etki etmesi anlamına gelir ve skor kartında mantıksız puanlara yol açar. Bu değişkenin WoE değerinin gayrimenkul kredisi (0,28) ve kredi kullanım oranı (0,21) ile korelasyonlu olması, işaretin dönmesinin nedeni olarak görülmüştür. Önce IV < 0,02 olan değişken çıkarılmış, ardından işareti pozitif olan değişkenler en büyüğünden başlanarak teker teker elenmiş ve model her adımda yeniden kurulmuştur. Bu işlem sonunda bütün katsayıları negatif olan dokuz değişkenli model elde edilmiştir. Modelin katsayıları Tablo 4.5’te verilmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.5 WoE-LR modelinin katsayıları (L2 cezalı model ve cezasız EÇO kestirimi)
:::

| Değişken | $\beta$ ($C=0{,}1$) | $\beta$ (EÇO) | Std. hata | $z$ | $p$ değeri |
|:--|--:|--:|--:|--:|--:|
| Sabit terim ($\alpha$) | −2,607 | −2,607 | 0,015 | −172,29 | < 0,001 |
| Kredi kullanım oranı | −0,616 | −0,614 | 0,015 | −41,53 | < 0,001 |
| Yaş | −0,379 | −0,387 | 0,033 | −11,77 | < 0,001 |
| 30-59 gün gecikme | −0,515 | −0,514 | 0,016 | −33,12 | < 0,001 |
| Borç oranı | −0,808 | −0,821 | 0,051 | −16,11 | < 0,001 |
| Aylık gelir | −0,128 | −0,127 | 0,056 | −2,27 | 0,023 |
| 90+ gün gecikme | −0,526 | −0,526 | 0,014 | −38,96 | < 0,001 |
| Gayrimenkul kredisi | −0,528 | −0,554 | 0,063 | −8,86 | < 0,001 |
| 60-89 gün gecikme | −0,383 | −0,384 | 0,017 | −22,82 | < 0,001 |
| Bakmakla yükümlü kişi | −0,244 | −0,279 | 0,079 | −3,53 | < 0,001 |

Tabloda standart hata, $z$ ve $p$ değerleri cezasız EÇO kestiriminden alınmıştır. Bütün katsayılar %5 düzeyinde anlamlıdır. Ceza terimi seçilen $C$ değerinde katsayıları çok az değiştirmiştir; iki kestirim arasındaki en büyük fark 0,035’tir. Aylık gelirin katsayısı küçüktür ve %5 düzeyinde ancak anlamlıdır. Bu sonuç, gelirin bilgisinin büyük ölçüde borç oranı ve kredi kullanım oranı tarafından zaten taşındığını göstermektedir.

## 4.5 Model Başarımı

Modellerin test kümesindeki başarımları Tablo 4.6’da verilmiştir. Eşik değeri, her model için Youden J istatistiğine göre test kümesinde belirlenmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.6 Modellerin test kümesindeki başarımı (45.000 başvuru)
:::

| Ölçüt | Ham değişkenli LR | WoE-LR (11 değişken) | WoE-LR skor kartı (9 değişken) |
|:--|--:|--:|--:|
| AUC | 0,845 | 0,858 | 0,858 |
| Gini | 0,691 | 0,716 | 0,715 |
| KS | 0,526 | 0,562 | 0,563 |
| Brier skoru | 0,0518 | 0,0502 | 0,0502 |
| Eşik olasılığı | 0,073 | 0,069 | 0,068 |
| Duyarlılık | 0,743 | 0,754 | 0,758 |
| Özgüllük | 0,783 | 0,808 | 0,805 |
| Kesinlik | 0,197 | 0,219 | 0,218 |

WoE-LR modeli bütün ölçütlerde ham değişkenli modelden daha başarılıdır. Bunun temel nedeni, WoE dönüşümünün kredi kullanım oranı ve yaş gibi değişkenlerin doğrusal olmayan ilişkilerini aralıklar aracılığıyla modele taşımasıdır. İki değişkenin çıkarılması başarımı pratikte değiştirmemiş, AUC değerindeki fark üçüncü basamakta kalmıştır. Eğitim kümesinde skor kartının AUC değeri 0,857’dir. Eğitim ve test değerlerinin bu kadar yakın olması modelde aşırı öğrenme olmadığını göstermektedir. Skor kartı, test kümesinde temerrüde düşen 3.008 müşterinin 2.280’ini (%75,8) yakalarken ödeyen müşterilerin %80,5’ini doğru sınıflandırmıştır. Kesinliğin düşük olması (%21,8) veri setindeki temerrüt oranının düşüklüğünden kaynaklanmaktadır. ROC ve kalibrasyon eğrileri Şekil 4.3’te verilmiştir.

::: {custom-style="SekilOrta"}
![](roc_kalibrasyon.png){width=6.0in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.3 Modellerin test kümesindeki ROC (a) ve kalibrasyon (b) eğrileri
:::

Kalibrasyon eğrisinde (Şekil 4.3b), test kümesi tahmin edilen olasılığa göre 10 eşit gruba ayrılmış ve tahmin edilen olasılıklar ile gözlenen temerrüt oranları karşılaştırılmıştır. WoE-LR modelinin noktaları köşegene oldukça yakındır, yani model olasılıkları doğru ölçekte tahmin etmektedir. Ham değişkenli model ise en riskli grupta gözlenen temerrüt oranı yaklaşık %34 iken ortalama %28’lik bir olasılık tahmin etmiş, yani bu gruptaki riski olduğundan düşük göstermiştir.

## 4.6 Skor Kartı

Skor kartı, 600 puanın 50:1 iyi/kötü oranına karşılık geleceği ve oranın her 20 puanda iki katına çıkacağı biçimde ölçeklendirilmiştir ($S_0 = 600$, $O_0 = 50$, PDO = 20). Eşitlik (2.13)’ten Faktör = 28,854 ve Ofset = 487,123 bulunmuştur. Eşitlik (2.14) ile hesaplanan puanlardan bir kesit Tablo 4.7’de verilmiştir. Dokuz değişkenin 57 aralığını içeren skor kartının tamamı proje deposundaki skor_karti.csv dosyasındadır (Ek A).

::: {custom-style="TabloBasligi"}
Tablo 4.7 Skor kartından bir kesit
:::

| Değişken | Aralık | WoE | Puan |
|:--|:--|--:|--:|
| Kredi kullanım oranı | 0,003 – 0,019 | 1,616 | 91,2 |
| | 0,273 – 0,445 | 0,259 | 67,1 |
| | 0,700 – 0,981 | −1,011 | 44,5 |
| | > 0,981 | −1,439 | 36,9 |
| 90+ gün gecikme | 0 | 0,396 | 68,5 |
| | 1 | −1,961 | 32,7 |
| | 2 ve üzeri | −2,849 | 19,2 |
| Yaş | 33’ten küçük | −0,562 | 56,3 |
| | 72’den büyük | 1,154 | 75,1 |

Skor kartının okunması oldukça kolaydır. Örneğin kredi kullanım oranı %70’in üzerine çıkan bir müşteri, en iyi aralığa göre en az 47 puan kaybetmektedir. Tek bir 90 gün gecikme ise yaklaşık 36 puan kaybına yol açmaktadır. Test kümesinde skorlar 414 ile 634 arasında değişmiştir. Ödeyen müşterilerin ortalama skoru 586,8, temerrüde düşen müşterilerin ortalama skoru ise 530,2’dir. Youden eşiği olan 0,068 olasılık değeri yaklaşık 563 puana karşılık gelmektedir. Skor dağılımları Şekil 4.4’te gösterilmiştir.

::: {custom-style="SekilOrta"}
![](score_hist.png){width=4.4in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.4 Test kümesinde ödeyen ve temerrüde düşen müşterilerin skor dağılımları
:::

## 4.7 Global Açıklamalar

Global açıklamalarda modelin bütün test kümesindeki davranışı incelenmiştir. İlk olarak ham değişkenli modelin standartlaştırılmış katsayıları incelenmiştir. Standartlaştırma nedeniyle katsayılar, bir standart sapmalık artışın log-odds üzerindeki etkisini gösterir ve birbirleriyle karşılaştırılabilir.

Kredi kullanım oranındaki bir standart sapmalık artış temerrüt oranını yaklaşık iki katına çıkarmaktadır (odds oranı $e^{0{,}675} = 1{,}96$). Yaş ise riski azaltan tek güçlü değişkendir (odds oranı 0,82). Ancak bu yorum yalnızca doğrusal ilişki varsayımı altında geçerlidir. WoE-LR modelinde ise katsayılar WoE ölçeğinde olduğundan doğrudan karşılaştırılamaz. Bu modelin global açıklaması için test kümesindeki 45.000 başvurunun SHAP değerleri Önerme 3.1 ile hesaplanmış ve ortalama mutlak değerleri Şekil 4.5’de verilmiştir.

::: {custom-style="SekilOrta"}
![](shap_bar.png){width=4.1in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.5 WoE-LR modelinde değişkenlerin ortalama mutlak SHAP değerleri (test kümesi)
:::

Kredi kullanım oranı ortalama 0,547 log-odds etkiyle açık ara en önemli değişkendir. Onu 30-59 gün gecikme (0,241), yaş (0,177), borç oranı (0,153) ve 90+ gün gecikme (0,147) izlemektedir. 90+ gün gecikmenin IV değeri en yüksek ikinci değer olmasına rağmen SHAP sıralamasında beşinci olması dikkat çekicidir. Bunun nedeni, Önerme 3.1’de görüldüğü gibi SHAP değerinin başvurunun ortalamadan uzaklığına bağlı olmasıdır. Müşterilerin %94’ünde bu değişken 0 olduğundan çoğu başvuruda katkısı küçüktür, ancak gecikmesi olan az sayıdaki müşteride katkısı çok büyüktür. SHAP ve IV sıralamaları arasındaki Spearman sıra korelasyonu 0,70’tir. Bu ayrıntı, her başvuru için SHAP değerlerinin değişken değerine göre renklendirildiği Şekil 4.6’de açıkça görülmektedir.

::: {custom-style="SekilOrta"}
![](shap_beeswarm.png){width=4.6in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.6 Test kümesindeki başvuruların SHAP değerleri (renk değişkenin değerini gösterir)
:::

Şekil 4.6’de noktaların sürekli bir bulut yerine birkaç dikey grup oluşturduğu görülmektedir. WoE dönüşümünde her aralığa tek bir değer atandığı için bir değişkenin alabileceği SHAP değeri sayısı, o değişkenin aralık sayısı kadardır. Kredi kullanım oranı yüksek (kırmızı) olan başvurularda SHAP değerleri pozitif, yani risk artırıcıdır. Yaşta ise genç başvuru sahipleri (mavi) pozitif tarafta yer almaktadır. Değişkenlerin etkisinin biçimi Şekil 4.7’daki kısmi bağımlılık ve ICE eğrileriyle incelenmiştir.

::: {custom-style="SekilOrta"}
![](pdp.png){width=6.0in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.7 Kredi kullanım oranı ve yaş için kısmi bağımlılık (kırmızı) ve ICE (mavi) eğrileri
:::

Eğrilerin basamaklı yapısı WoE aralıklarından kaynaklanmaktadır. Kredi kullanım oranı arttıkça temerrüt olasılığı monoton olarak artmakta, yaş arttıkça ise azalmaktadır. ICE eğrilerinin birbirine paralel olmaması dikkat çekicidir. Model log-odds ölçeğinde toplamsal olsa da sigmoid fonksiyonu nedeniyle olasılık ölçeğinde, zaten riskli olan müşterilerde aynı değişiklik daha büyük bir olasılık artışına yol açmaktadır.

## 4.8 Yerel Açıklamalar: Reddedilen Bir Başvuru

Yerel açıklamaları göstermek için test kümesinden, model tarafından reddedilen ve gerçekte de temerrüde düşen bir başvuru seçilmiştir. Bu başvurunun tahmin edilen temerrüt olasılığı 0,312, skoru ise 509,9’dur. Skor, 563 puanlık eşiğin altında kaldığı için başvuru reddedilmiştir. Başvurunun değişken değerleri, SHAP değerleri ve skor kartı puanları Tablo 4.8’de verilmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.8 Reddedilen başvurunun değişken değerleri, SHAP değerleri ve skor kartı puanları
:::

| Değişken | Değer | SHAP ($\phi_i$) | SHAP (puan) | Puan | Kaybedilen puan |
|:--|--:|--:|--:|--:|--:|
| Kredi kullanım oranı | 0,965 | 0,920 | −26,5 | 44,5 | 46,7 |
| 60-89 gün gecikme | 2 | 1,121 | −32,3 | 32,0 | 33,7 |
| Borç oranı | 0,765 | 0,507 | −14,6 | 48,6 | 21,6 |
| Yaş | 32 | 0,256 | −7,4 | 56,3 | 18,8 |
| Aylık gelir | 1750 | 0,041 | −1,2 | 61,4 | 2,6 |
| Bakmakla yükümlü kişi | 1 | 0,030 | −0,9 | 61,7 | 1,8 |
| 30-59 gün gecikme | 0 | −0,144 | 4,2 | 70,4 | 0,0 |
| 90+ gün gecikme | 0 | −0,079 | 2,3 | 68,5 | 0,0 |
| Gayrimenkul kredisi | 1 | −0,124 | 3,6 | 66,4 | 0,0 |
| **Toplam** | | **2,526** | **−72,9** | **509,9** | |

SHAP taban değeri $\phi_0 = -3{,}316$ log-odds’tur ve 582,8 puanlık bir taban skora karşılık gelir. Başvurunun SHAP değerlerinin toplamı 2,526’dır ve $\phi_0 + \sum \phi_i = -0{,}789$ değeri, modelin log-odds tahmini olan $\ln(0{,}312/0{,}688) = -0{,}789$ ile aynıdır. Puan cinsinden de taban skordan 72,9 puan düşüldüğünde başvurunun skoru olan 509,9 elde edilmektedir. Bu sonuç Eşitlik (3.8)’i sayısal olarak doğrulamaktadır. SHAP açıklaması Şekil 4.8’da şelale grafiği olarak verilmiştir.

::: {custom-style="SekilOrta"}
![](shap_waterfall.png){width=4.9in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.8 Reddedilen başvurunun SHAP şelale grafiği (log-odds ölçeği)
:::

SHAP açıklamasına göre başvurunun reddedilmesinde en büyük pay iki kez 60-89 gün gecikme yaşanmış olmasına (+1,12) aittir. Bunu %96,5’lik kredi kullanım oranı (+0,92) ve yüksek borç oranı (+0,51) izlemektedir. Hiç 30-59 ve 90+ gün gecikmesi olmaması ve bir gayrimenkul kredisine sahip olunması ise riski bir miktar azaltmıştır.

Skor kartının ret gerekçeleri ise sırasıyla kredi kullanım oranı (46,7 puan), 60-89 gün gecikme (33,7 puan) ve borç oranıdır (21,6 puan). Üç değişken aynıdır ancak ilk iki değişkenin sırası farklıdır. Bölüm 3.5’te belirtildiği gibi SHAP ortalama başvuruyu, ret gerekçeleri ise en iyi aralığı referans alır. Ortalama bir müşterinin kredi kullanım oranı zaten orta düzeydedir. Bu nedenle başvurunun bu değişkende ortalamaya göre kaybı en iyi değere göre kaybından küçüktür. Buna karşılık müşterilerin büyük çoğunluğunda hiç 60-89 gün gecikme olmadığından ortalama ile en iyi değer neredeyse aynıdır. Hangi referansın kullanılacağı bir model sorusu değil, bir iletişim sorusudur. “Neden reddedildim?” sorusuna ret gerekçeleri, “Benim durumum ortalama bir başvurudan nasıl ayrılıyor?” sorusuna ise SHAP değerleri daha doğrudan bir cevap verir.

Aynı başvuru için LIME açıklaması 5.000 örnekle hesaplanmış ve Şekil 4.9’de verilmiştir.

::: {custom-style="SekilOrta"}
![](lime.png){width=4.9in}
:::

::: {custom-style="SekilBasligi"}
Şekil 4.9 Reddedilen başvurunun LIME açıklaması
:::

LIME açıklamasında en büyük ağırlık, riski azaltan yönde “90+ gün gecikme ≤ 0” koşuluna (−0,136) verilmiştir. Bunu “30-59 gün gecikme ≤ 0” (−0,077), “60-89 gün gecikme > 0” (+0,076) ve “Kredi kullanım oranı > 0,56” (+0,068) koşulları izlemektedir. LIME ağırlıkları olasılık ölçeğindedir ve başvurunun ait olduğu çeyreğin diğer çeyreklere göre farkını gösterir. Bu nedenle sayısal değerleri SHAP değerleriyle doğrudan karşılaştırılamaz. Bununla birlikte iki yöntemin sıralaması belirgin biçimde farklıdır. SHAP’ta küçük bir olumlu katkı olarak görünen 90+ gün gecikme yokluğu, LIME’da en önemli değişken olmuştur. Bunun nedeni LIME’ın çevrede ürettiği örneklerde bu değişkene eğitim dağılımından değer çekmesi ve 90+ gün gecikmesi olan az sayıdaki örnekte olasılığın çok yükselmesidir. Ayrıca LIME’ın yerel modelinin başvuru için tahmini 0,181’dir. Bu değer modelin gerçek tahmini olan 0,312’den oldukça uzaktır ve yerel modelin $R^2$ değeri 0,70’tir. Yani LIME açıklaması modeli bu noktada yalnızca yaklaşık olarak temsil etmektedir.

Karşılaştırma için model tarafından onaylanan ve borcunu ödeyen bir başvuru da incelenmiştir. Bu başvurunun temerrüt olasılığı 0,011, skoru ise 617,4’tür. Kararı belirleyen değişkenler 76 yaşında olunması (−0,39) ve %9,2 gibi düşük bir kredi kullanım oranıdır (−0,38).

## 4.9 Açıklamaların Doğrulanması

Açıklama yöntemlerinin güvenilirliğini sınamak için dört kontrol yapılmıştır. Sonuçlar Tablo 4.9’da özetlenmiştir.

::: {custom-style="TabloBasligi"}
Tablo 4.9 Açıklamaların doğrulama sonuçları
:::

| Kontrol | Sonuç |
|:--|:--|
| Kapalı form SHAP ile tam Shapley toplamı (Eşitlik 3.1, $2^9=512$ koalisyon) arasındaki en büyük fark | $6{,}0 \times 10^{-15}$ |
| Kapalı form SHAP ile shap kütüphanesinin LinearExplainer sonucu arasındaki en büyük fark | 0 |
| Verimlilik: $|\phi_0 + \sum_i \phi_i - f(\mathbf{x})|$ (45.000 başvuru, en büyük değer) | $1{,}8 \times 10^{-15}$ |
| LIME kararlılığı: 10 farklı tohum için ilk 5 değişken kümelerinin ortalama Jaccard benzerliği | 1,00 |
| LIME yerel modelinin uyumu ($R^2$) | 0,70 |
| SHAP hesaplama süresi (45.000 başvurunun tamamı) | 0,05 s |
| LIME hesaplama süresi (tek başvuru, 5.000 örnek) | 0,16 s |

Tam Shapley hesabında Eşitlik (3.3)’teki beklenen değer, eğitim kümesinden rastgele seçilen 200 başvuru üzerinden alınmış ve 512 koalisyonun hepsi için modelin çıktısı hesaplanmıştır. Bu hesap yaklaşık 3 saniye sürmüştür. Kapalı formdaki SHAP değerleriyle tam Shapley değerleri arasındaki en büyük fark $6{,}0 \times 10^{-15}$ bulunmuştur. Bu fark kayan nokta yuvarlama hatası mertebesindedir ve Önerme 3.1’in sayısal bir doğrulamasıdır.

LIME bu başvuru için kararlı sonuç vermiştir. On farklı rastgele tohumda en önemli beş değişken her seferinde aynı çıkmış, ağırlıkların standart sapması en fazla 0,007 olmuştur. Hesaplama süreleri ise iki yöntem arasındaki önemli bir pratik farkı göstermektedir. Kapalı formdaki SHAP değerleri 45.000 başvurunun tamamı için 0,05 saniyede hesaplanmıştır. LIME ise tek bir başvuru için 0,16 saniye sürmüştür ve aynı sayıda başvuruyu açıklamak yaklaşık iki saat sürecektir.

# 5. SONUÇLAR VE ÖNERİLER

Bu çalışmada açıklanabilir yapay zekâ yöntemleriyle desteklenmiş bir kredi skorlama modeli geliştirilmiştir. Lojistik regresyona dayalı bir skor kartı kurulmuş, modelin kararları katsayılar, skor kartı ret gerekçeleri, SHAP, LIME ve kısmi bağımlılık grafikleriyle açıklanmıştır. Uygulamada 150.000 başvurudan oluşan Give Me Some Credit veri seti kullanılmıştır.

## 5.1 Elde Edilen Sonuçlar

Çalışmadan elde edilen başlıca sonuçlar şunlardır:

1. WoE dönüşümlü lojistik regresyon modeli test kümesinde 0,858 AUC, 0,715 Gini ve 0,563 KS değerine ulaşmıştır. Model, ham değişkenli lojistik regresyondan (0,845 AUC) daha başarılı ve daha iyi kalibre olmuştur. WoE dönüşümü, doğrusal bir modelin doğrusal olmayan ilişkileri yakalamasını sağlamıştır.
2. Bilgi değeri düşük bir değişken ile katsayı işareti beklenenin tersine çıkan bir değişkenin modelden çıkarılması başarımı değiştirmemiş, ancak skor kartının mantıksal tutarlılığını sağlamıştır. Bu sonuç, yorumlanabilirlik için yapılan bir düzenlemenin her zaman doğruluk kaybı getirmediğini göstermektedir.
3. Temerrüt riskini en çok etkileyen değişkenin kredi kullanım oranı olduğu, bunu gecikme geçmişi, yaş ve borç oranının izlediği bulunmuştur.
4. Lojistik regresyon için SHAP değerlerinin $\phi_i = \beta_i(z_i - \mathbb{E}[z_i])$ kapalı formuna sahip olduğu ispatlanmış ve bu sonuç tam Shapley hesabıyla $10^{-15}$ mertebesinde doğrulanmıştır. Bu formül sayesinde açıklamalar, örneklemeye dayalı yöntemlerin aksine tam ve anlık olarak hesaplanabilmektedir.
5. SHAP değerlerinin skor kartı puanlarına doğrudan dönüştürülebildiği gösterilmiştir. SHAP ile ret gerekçeleri arasındaki farkın yalnızca referans noktasından (ortalama başvuru veya en iyi aralık) kaynaklandığı görülmüştür.
6. LIME bu çalışmada kararlı sonuçlar vermiştir. Ancak yerel modelinin uyumu sınırlı kalmış ve en önemli değişken konusunda SHAP’tan farklı bir sonuç üretmiştir. Bu nedenle tek başına ret gerekçesi üretmek için kullanılması önerilmemektedir.

Sonuç olarak, yüksek riskli kararlar için kara kutu bir modelin sonradan açıklanması yerine, iyi kurulmuş yorumlanabilir bir modelin Shapley tabanlı açıklamalarla birlikte kullanılmasının hem doğru hem de denetlenebilir bir çerçeve sunduğu sonucuna varılmıştır.

## 5.2 Öneriler ve İleriye Yönelik Çalışmalar

Bu çalışmadan hareketle ileride şu konular incelenebilir:

1. **Karmaşık modellerle karşılaştırma:** Gradyan artırma gibi topluluk modelleri kurularak lojistik regresyonla arasındaki doğruluk farkı ve TreeSHAP açıklamalarının skor kartı gerekçeleriyle uyumu incelenebilir.
2. **Bağımlı değişkenler için Shapley değerleri:** Bu çalışmada değişkenler bağımsız kabul edilmiştir. Değişkenler arasındaki bağımlılığı hesaba katan koşullu Shapley değerleri [25] ile sonuçların nasıl değiştiği araştırılabilir.
3. **Karşı olgusal açıklamalar:** Reddedilen bir başvuru sahibine “kredi kullanım oranınız %40’ın altına inerse başvurunuz onaylanır” gibi uygulanabilir öneriler sunan yöntemler eklenebilir.
4. **Adalet analizi:** Yaş gibi korunan özelliklerin karar üzerindeki etkisi SHAP değerleri yardımıyla ölçülebilir ve ayrımcılık riskine karşı denetlenebilir.
5. **Reddedilen başvuruların etkisi:** Veri setinde yalnızca kredi verilmiş müşteriler bulunmaktadır. Reddedilen başvuruların sonuçlarının da modele katıldığı ret çıkarımı yöntemleri uygulanabilir.
6. **Yerel verilerle uygulama:** Aynı yöntem Türkiye’deki bir bankanın verileriyle ve BDDK düzenlemeleri çerçevesinde uygulanabilir.

# KAYNAKLAR

::: {custom-style="Kaynak"}
[1] Durand, D., (1941), Risk Elements in Consumer Instalment Financing, National Bureau of Economic Research, New York.

[2] Thomas, L.C., Edelman, D.B., et al., (2002), Credit Scoring and Its Applications, SIAM, Philadelphia.

[3] Hand, D.J. ve Henley, W.E., (1997), "Statistical Classification Methods in Consumer Credit Scoring: A Review", Journal of the Royal Statistical Society: Series A, Vol.160, No.3, pp.523-541.

[4] Basel Committee on Banking Supervision, (2006), International Convergence of Capital Measurement and Capital Standards: A Revised Framework, Bank for International Settlements, Basel.

[5] Lessmann, S., Baesens, B., et al., (2015), "Benchmarking State-of-the-Art Classification Algorithms for Credit Scoring: An Update of Research", European Journal of Operational Research, Vol.247, No.1, pp.124-136.

[6] Rudin, C., (2019), "Stop Explaining Black Box Machine Learning Models for High Stakes Decisions and Use Interpretable Models Instead", Nature Machine Intelligence, Vol.1, No.5, pp.206-215.

[7] European Parliament and Council, (2016), Regulation (EU) 2016/679 (General Data Protection Regulation), Official Journal of the European Union, L 119, pp.1-88.

[8] Goodman, B. ve Flaxman, S., (2017), "European Union Regulations on Algorithmic Decision-Making and a 'Right to Explanation'", AI Magazine, Vol.38, No.3, pp.50-57.

[9] 6698 Sayılı Kişisel Verilerin Korunması Kanunu, (2016), Resmî Gazete, Sayı 29677, 7 Nisan 2016.

[10] European Parliament and Council, (2024), Regulation (EU) 2024/1689 (Artificial Intelligence Act), Official Journal of the European Union, L series, 12 July 2024.

[11] Barredo Arrieta, A., Díaz-Rodríguez, N., et al., (2020), "Explainable Artificial Intelligence (XAI): Concepts, Taxonomies, Opportunities and Challenges toward Responsible AI", Information Fusion, Vol.58, pp.82-115.

[12] Baesens, B., Van Gestel, T., et al., (2003), "Benchmarking State-of-the-Art Classification Algorithms for Credit Scoring", Journal of the Operational Research Society, Vol.54, No.6, pp.627-635.

[13] Lundberg, S.M. ve Lee, S.-I., (2017), "A Unified Approach to Interpreting Model Predictions", Advances in Neural Information Processing Systems 30 (NIPS 2017), Long Beach, pp.4765-4774.

[14] Ribeiro, M.T., Singh, S., et al., (2016), "'Why Should I Trust You?': Explaining the Predictions of Any Classifier", Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, San Francisco, pp.1135-1144.

[15] Bussmann, N., Giudici, P., et al., (2021), "Explainable Machine Learning in Credit Risk Management", Computational Economics, Vol.57, No.1, pp.203-216.

[16] Siddiqi, N., (2006), Credit Risk Scorecards: Developing and Implementing Intelligent Credit Scoring, John Wiley & Sons, Hoboken.

[17] Hosmer, D.W., Lemeshow, S., et al., (2013), Applied Logistic Regression, 3rd Edition, John Wiley & Sons, Hoboken.

[18] Hastie, T., Tibshirani, R., et al., (2009), The Elements of Statistical Learning: Data Mining, Inference, and Prediction, 2nd Edition, Springer, New York.

[19] Youden, W.J., (1950), "Index for Rating Diagnostic Tests", Cancer, Vol.3, No.1, pp.32-35.

[20] Fawcett, T., (2006), "An Introduction to ROC Analysis", Pattern Recognition Letters, Vol.27, No.8, pp.861-874.

[21] Brier, G.W., (1950), "Verification of Forecasts Expressed in Terms of Probability", Monthly Weather Review, Vol.78, No.1, pp.1-3.

[22] Molnar, C., (2022), Interpretable Machine Learning: A Guide for Making Black Box Models Explainable, 2nd Edition, christophm.github.io/interpretable-ml-book.

[23] Doshi-Velez, F. ve Kim, B., (2017), "Towards a Rigorous Science of Interpretable Machine Learning", arXiv preprint, arXiv:1702.08608.

[24] Shapley, L.S., (1953), "A Value for n-Person Games", Contributions to the Theory of Games II, Annals of Mathematics Studies 28, Princeton University Press, pp.307-317.

[25] Aas, K., Jullum, M., et al., (2021), "Explaining Individual Predictions When Features Are Dependent: More Accurate Approximations to Shapley Values", Artificial Intelligence, Vol.298, 103502.

[26] Lundberg, S.M., Erion, G., et al., (2020), "From Local Explanations to Global Understanding with Explainable AI for Trees", Nature Machine Intelligence, Vol.2, No.1, pp.56-67.

[27] Alvarez-Melis, D. ve Jaakkola, T.S., (2018), "On the Robustness of Interpretability Methods", arXiv preprint, arXiv:1806.08049.

[28] Friedman, J.H., (2001), "Greedy Function Approximation: A Gradient Boosting Machine", Annals of Statistics, Vol.29, No.5, pp.1189-1232.

[29] Goldstein, A., Kapelner, A., et al., (2015), "Peeking Inside the Black Box: Visualizing Statistical Learning with Plots of Individual Conditional Expectation", Journal of Computational and Graphical Statistics, Vol.24, No.1, pp.44-65.

[30] Pedregosa, F., Varoquaux, G., et al., (2011), "Scikit-learn: Machine Learning in Python", Journal of Machine Learning Research, Vol.12, pp.2825-2830.

[31] Seabold, S. ve Perktold, J., (2010), "Statsmodels: Econometric and Statistical Modeling with Python", Proceedings of the 9th Python in Science Conference, Austin, pp.92-96.

[32] Kaggle, (2011), Give Me Some Credit, https://www.kaggle.com/c/GiveMeSomeCredit (Erişim tarihi: 14.12.2026).
:::

# EKLER

## EK A: Proje Deposu ve Kodlar

Çalışmada kullanılan bütün kodlar, sonuçlar ve şekiller “kredi-skorlama-xai” adlı proje deposunda toplanmıştır. Proje `pip install -r requirements.txt` ve `python main.py` komutlarıyla yaklaşık 30 saniyede baştan sona yeniden çalıştırılabilir. Veri dosyası bulunamazsa otomatik olarak indirilir. Deponun yapısı şöyledir:

```
kredi-skorlama-xai/
├── main.py            Bütün adımları sırayla çalıştırır
├── requirements.txt   Kütüphane sürümleri
├── data/README.md     Veri kaynağı açıklaması
├── src/config.py      Sabitler ve skor kartı parametreleri
├── src/data.py        Veri indirme, bölme ve ön işleme
├── src/woe.py         WoE dönüşümü ve bilgi değeri
├── src/model.py       Lojistik regresyon, ölçütler ve skor kartı
├── src/explain.py     Kapalı form SHAP, tam Shapley ve LIME
├── src/plots.py       Şekiller
└── results/           Sonuçlar, skor kartı ve şekiller
```

Önerme 3.1’deki kapalı form SHAP hesabı (`src/explain.py`) aşağıda verilmiştir. Eşitlik (3.1)’in bütün koalisyonlar üzerinden doğrudan hesabı ve WoE dönüşümü aynı depodaki `exact_shapley` fonksiyonu ile `src/woe.py` dosyasında yer almaktadır.

```
def linear_shap(model, X, background):
    Z, Zb = model.woe.transform(X), model.woe.transform(background)
    beta = model.lr.coef_[0]
    mu = Zb.mean().values
    phi = (Z.values - mu) * beta           # Eşitlik (3.4)
    base = model.lr.intercept_[0] + beta @ mu   # phi_0
    return phi, base
```

# ÖZGEÇMİŞ

::: {custom-style="OzgecmisSatiri"}
Ad Soyad⇥Ahmet Behlül Kendirli

Doğum Tarihi⇥17.08.2004

Doğum Yeri⇥İstanbul

Lise⇥2018 - 2022 Özel İhlas Bahçelievler Fen Lisesi

Staj Yaptığı Yerler⇥Tarfin Tarım A.Ş. (11 ay)

Önceki Tez⇥Bir Boyutlu Zamana Bağlı Problemlerin Sonlu Elemanlar Yöntemi ile Çözümü, Çok Disiplinli Tasarım Projesi, 2026
:::
