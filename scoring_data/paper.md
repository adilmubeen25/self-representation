On Linear Separation Capacity of Self-Supervised
Representation Learning
Shulei Wang
University of Illinois at Urbana-Champaign
(May 7, 2024)
Abstract
Recent advances in self-supervised learning have highlighted the efficacy of data
augmentation in learning data representation from unlabeled data. Training a lin-
ear model atop these enhanced representations can yield an adept classifier. Despite
the remarkable empirical performance, the underlying mechanisms that enable data
augmentation to unravel nonlinear data structures into linearly separable represen-
tations remain elusive. This paper seeks to bridge this gap by investigating under
what conditions learned representations can linearly separate manifolds when data is
drawn from a multi-manifold model. Our investigation reveals that data augmen-
tation offers additional information beyond observed data and can thus improve the
information-theoretic optimal rate of linear separation capacity. In particular, we show
that self-supervised learning can linearly separate manifolds with a smaller distance
than unsupervised learning, underscoring the additional benefits of data augmentation.
Our theoretical analysis further underscores that the performance of downstream lin-
ear classifiers primarily hinges on the linear separability of data representations rather
than the size of the labeled data set, reaffirming the viability of constructing efficient
classifiers with limited labeled data amid an expansive unlabeled data set.
∗Address for Correspondence: Department of Statistics, University of Illinois at Urbana-Champaign, 605
E. Springfield Ave., Champaign, IL 61820 (Email: shuleiw@illinois.edu).
1arXiv:2310.19041v2  [stat.ML]  5 May 2024

1 Introduction
1.1 Self-Supervised Representation Learning
The recent advance in large-scale machine learning models demonstrates their superior ca-
pacity and performance in various fields (Vaswani et al., 2017), but also demands millions of
labeled samples for training, which can be inaccessible in some applications Dosovitskiy et al.
(2021). Self-supervised pre-training and transfer learning are introduced to address the chal-
lenge of scarce labeled data in natural language processing and computer vision. Unlike the
classical supervised learning framework, the current self-supervised learning framework usu-
ally involves two steps: self-supervised pre-training and fine-tuning in the downstream task.
In the pre-training stage, self-supervised learning first learns data representations/features
from a large unlabeled dataset and pseudo-labels automatically generated from the unlabeled
data (Hjelm et al., 2018; Bachman et al., 2019; Chen et al., 2020b; He et al., 2020; Chen
and He, 2021; Zbontar et al., 2021; He et al., 2022). The pre-trained representations are
then transferred to train a full model via fine-tuning on a labeled dataset in the downstream
task (Kumar et al., 2022). A comprehensive review is available in Balestriero et al. (2023).
Recent progress shows that self-supervised pre-training can reduce the need for external su-
pervision and extract information from a large amount of unlabeled data more efficiently
than classical unsupervised learning methods (LeCun, 2022). Due to these beneficial prop-
erties, self-supervised learning has been widely used in the pre-training of large foundational
models (Zhou et al., 2023). For instance, self-supervised pre-training has played a crucial
role in the success of recent large language models, such as BERT (Devlin et al., 2019) and
GPT (Radford et al., 2018, 2019).
Generating pseudo labels from unlabeled data is a pivotal component of self-supervised
representation learning and a significant departure from traditional supervised and unsu-
pervised learning methods. Various approaches to pseudo label generation are employed in
different applications of self-supervised pre-training, including data masking (Brown et al.,
2020; He et al., 2022), data augmentation (Chen et al., 2020b; Zbontar et al., 2021), and
multi-modal data fusion (Akbari et al., 2021). These generated pseudo labels serve as su-
2

pervisory signals in self-supervised representation learning, with the trained representations
subsequently fine-tuned for diverse downstream tasks. Notably, empirical observations sug-
gest that linear probing of learned representations, achieved by training a linear model on top
of frozen representations, can surpass training all parameters of the same model from scratch
(Chen et al., 2020b,c; Kumar et al., 2022). This implies that the representations acquired
through self-supervised pre-training exhibit linear separability, enhancing downstream task
efficiency via a linear model. Given these intriguing empirical findings, questions arise about
why training with pseudo labels yields linearly separable representations and what underly-
ing structural information self-supervised representation learning captures through pseudo
labels. This paper endeavors to address these questions by theoretically investigating the
linear separation capacity of self-supervised representation learning when pseudo labels are
generated using data augmentation.
Motivated by recent empirical successes, numerous existing studies have embarked on
exploring the theoretical foundations of self-supervised pre-training’s advantages in down-
stream tasks (Tsai et al., 2020; Tian et al., 2020b; Wen and Li, 2022; Saunshi et al., 2022; Ca-
bannes et al., 2023). Specifically, a prevalent approach to investigating self-supervised learn-
ing is grounded in the context of linear representation or linear prediction functions (Tosh
et al., 2021; Lee et al., 2021; Wen and Li, 2021; Wang, 2022b; Kumar et al., 2022). While the
linear framework facilitates precise characterization and insightful insights in this specific sce-
nario, it may fall short of comprehensively elucidating the triumph of self-supervised learning,
given the inherently nonlinear nature of data distributions. In addition to linear structures,
existing endeavors have embraced more adaptable models, including conditional distribu-
tions of discrete latent variables (Arora et al., 2019), distributions on graphs (Wei et al.,
2020; Balestriero and LeCun, 2022), nonlinear representations via kernels (Johnson et al.,
2022), and manifolds (HaoChen et al., 2021; Wang, 2022a). Despite the remarkable progress,
the mechanisms behind how and why pseudo labels facilitate the transformation of nonlinear
structures into linearly separable representations remain enigmatic. To bridge this gap, our
study delves into self-supervised learning within a multi-manifold model, demonstrating the
pivotal role of pseudo labels in learning linearly separable representations, particularly when
3

manifolds are close to each other.
1.2 Linearly Separable Representation and Unsupervised Learn-
ing
In this and the next subsections, we demonstrate the key idea and results using a two-
manifold case, with a more generalized case and formal results provided in later sections.
Specifically, we consider the scenario where the observed data is drawn from a union of two
smooth and compact d-dimensional manifolds:
M=M+∪ M −,
where M+andM−correspond to distinct classes. The objective is to develop a classifier
that distinguishes data originating from these two manifolds. In representation learning, our
aim is to construct a mapping Θ : M → RSfrom the observed data, enabling us to build
a more effective classifier using Θ( x) as opposed to the conventional data representation x.
Recent advancements in self-supervised representation learning have indicated that a simple
linear classifier can achieve perfect accuracy in downstream tasks when a linearly separable
representation Θ( x) can be learned. Formally, the data representation Θ( x) is considered
linearly separable if there exists a weight vector w∈RSsatisfying
sup
x∈M +wTΘ(x)<inf
x∈M−wTΘ(x).
Given a dataset ( X1, . . . , X n) randomly drawn from M, it is natural to inquire about the
conditions under which consistent learning of linearly separable representations is possible,
as well as the potential benefits of using pseudo labels to enhance the learning process.
To address these questions, we first analyze the performance of the graph Laplacian-
based method, a classical unsupervised learning approach widely used in spectral clustering
methods (Ng et al., 2001; Belkin and Niyogi, 2003; Coifman and Lafon, 2006; Von Luxburg,
2007; Arias-Castro et al., 2017; Garc´ ıa Trillos et al., 2021; Chen and Yang, 2021). Our
investigation reveals that the resulting representation converges to a linearly separable one
4

when the manifolds are well-separated, as indicated by the condition
δ(M)≫logn
n1/d
, (1)
where δ(M) represents the smallest Euclidean distance between M+andM−, given by
δ(M) := inf
x∈M +,y∈M−∥x−y∥.
When the condition (1) is not met, our analysis demonstrates that there exists an instance
in which the graph Laplacian-based method treats Mas a single manifold rather than a
union of two separated manifolds. Furthermore, we establish an information-theoretic lower
bound, revealing that any method fundamentally struggles to differentiate a single manifold
from a union of multiple manifolds with
δ(M)≤clogn
n1/d
,
where cis a sufficiently small constant. These findings indicate that condition (1) serves as
a necessary and sufficient requirement for learning linearly separable representation in the
context of observing an unlabeled data set. Importantly, the graph Laplacian-based method
achieves rate-optimal linear separation capacity in the two-manifold setting. This leads us to
the question of whether there are strategies to enhance the linear separation capacity stated
in (1) by leveraging additional information.
1.3 Data Augmentation Improves Linear Separation Capacity
The graph Laplacian-based method is efficient at separating two manifolds but often over-
looks a rich source of invariant structures present in the observed data across many applica-
tions. For instance, an image can represent the same context and be considered equivalent
even after applying data augmentation techniques such as flipping, rotation, and cropping
(Shorten and Khoshgoftaar, 2019; Chen et al., 2020a). To capture such invariant structures
in the data, we can extend our assumption that each M+andM−is an isometric embedding
of a product manifold:
M+=T+(Ns,+× N v,+) and M−=T−(Ns,−× N v,−),
5

where T+andT−are isometric diffeomorphisms. Here, Ns,+andNs,−represent the ds-
dimensional manifold capturing the data augmentation invariant structure, while Nv,+and
Nv,−correspond to the dv-dimensional manifolds related to irrelevant structure due to data
augmentation. A similar product manifold model is also employed in Lederman and Talmon
(2018); Wang (2022a). A toy example of a single product manifold is illustrated in Figure 1.
This model offers a straightforward approach to modeling the data augmentation process.
For instance, when Xi∈ M +, we can express the data point as Xi=T+(ϕi, ψi), where
ϕi∈ N s,+andψi∈ N v,+, and describe its augmented data as X′
i=T+(ϕi, ψ′
i), where ψ′
iis
randomly drawn from Nv,+. Similarly, when Xi∈ M −,ψ′
iis drawn randomly from Nv,−.
Data AugmentationData Augmentation
Figure 1: A toy example of a single product manifold: the circle with major radius captures
data augmentation invariant structure, and the circle with minor radius captures irrelevant
structure due to data augmentation. Data augmentation can help randomly draw samples
from each smaller circle.
Unlike classical unsupervised techniques, self-supervised learning explores the aforemen-
tioned invariant structure of observed data when pseudo labels are generated by data aug-
mentation. Specifically, the representations learned by most existing data-augmentation
based self-supervised learning methods aim to preserve similarity between augmented data,
i.e., Θ( Xi)≈Θ(X′
i). Can we better learn a linearly separable representation by exploiting
the similarity of augmented data? To address this question, this paper studies the perfor-
mance of Augmentation Invariant Manifold Learning (AIML), introduced in Wang (2022a),
as it simultaneously leverages the manifold’s low dimensionality and the structure induced
6

by augmented data. Capturing the invariant structure in data doesn’t appear directly re-
lated to linear separation capacity, bacause it’s often believed that data augmentation helps
to reduce redundant information (Chen et al., 2020a; Wang, 2022b). However, our investiga-
tion suggests that augmentation invariant manifold learning can surprisingly yield a linearly
separable representation by requiring a smaller distance between manifolds than the graph
Laplacian-based method, i.e.,
δ(M)≫logn
n1/ds
. (2)
In other words, the linear separation capacity of augmentation invariant manifold learning
relies solely on the dimension of the data augmentation invariant structure. These results
suggest that selecting a data augmentation method that maintains a concise invariant struc-
ture (i.e., smaller ds) can better facilitate the learning of a linearly separable representation.
When data augmentation can be applied, our analysis further demonstrates that no method
can consistently discern whether the observed data is drawn from a single manifold or a
union of multiple manifolds with
δ(M)≤clogn
n1/ds
for some sufficiently small constant c. Combined with the upper bound in (2), we observe that
augmentation invariant manifold learning can achieve rate-optimal linear separation capacity
when exploring the invariant structure within observed data through data augmentation.
1.4 Impact on Downstream Classifier
If we compare unsupervised and self-supervised learning, data augmentation can improve
the optimal rate of linear separation capacity by
logn
n1/d
⇒logn
n1/ds
.
In other words, through data augmentation, self-supervised learning can achieve separation
between manifolds with a finer resolution, detecting differences between manifolds in greater
detail compared to unsupervised learning. However, how does this improved linear separation
capacity impact downstream analysis?
7

To investigate the impact on downstream analysis, we consider training a logistic re-
gression, one of the most widely used linear classifiers, on top of learned representations to
predict whether data originates from M+orM−. The logistic regression is trained using
gradient descent on a limited labeled dataset. Our investigation reveals that the misclassifi-
cation rate of the resulting logistic classifier primarily hinges on how effectively the learned
data representation linearly separates the data, rather than the size of the labeled dataset
in downstream tasks. In other words, training on a modest number of labeled samples can
lead to a precise linear classifier, as long as the nonlinear structure is disentangled by the
data representation learned from unlabeled samples. Consequently, with the aid of data
augmentation, the data representation learned through self-supervised learning can result
in a superior linear classifier for downstream analysis compared to unsupervised learning.
These theoretical findings are also validated through numerical examples.
2 Model and Linear Separable Representation
In this section, we generalize the two-manifold setting in the Introduction section to a multi-
manifold model.
2.1 A Multi-Manifold Model for Data Augmentation
The conventional representation of data is often in a high-dimensional space, but empirical
observations suggest that the data distribution in various applications, such as natural image
data (Pope et al., 2021), can be characterized by latent low-dimensional variables. In partic-
ular, the manifold assumption is commonly used to model the underlying low-dimensional
structure in high-dimensional space. Alongside the low-dimensional structure, data can ex-
hibit grouping into small clusters (Martinez and Saar, 2001; Basri and Jacobs, 2003; Fu
et al., 2005; Vidal and Ma, 2006). Motivated by these insights, we consider data drawn from
a union of multiple manifolds
M=M1∪ M 2∪. . .∪ M K,
8

where each Mk⊂RDis a smooth and compact manifold of dimension dkrepresenting a
distinct subclass of data. Each manifold Mkmay correspond to a subset of a category or
class, such as images of blue shirts, blue dresses, red shirts, and red dresses. We assume that
the manifolds M1, . . . ,MKare well-separated, meaning that
δ(M) := min
1≤k1<k2≤K
inf
x∈Mk1,y∈Mk2∥x−y∥
>0.
Here, δ(M) represents the smallest Euclidean distance between any pair of manifolds. Since
data augmentation transformations are believed not to change the subclass of data (Chen
et al., 2020a), we adopt a similar approach as in Wang (2022a) by assuming each Mkis an
isometric embedding of a product manifold (Figure 1)
Mk=Tk(Ns,k× N v,k),
where Tkis an isometric diffeomorphism, and Ns,k,Nv,kare two manifolds with dimensions
ds,kanddv,k, such that dk=ds,k+dv,k. Here, Ns,kandNv,krepresent Mk’s the invariant
structure of interest and irrelevant nuisance structures resulting from data augmentation,
respectively. For simplicity, we assume ds,1=. . .=ds,K=ds,dv,1=. . .=dv,K=dv, and
d1=. . .=dK=d.
Given the above multi-manifold assumption, we need to define how an observed data
point Xis sampled from Mand how the augmented data X′is sampled given a data point
X. We assume that the observed data point Xis drawn from a mixture distribution π
defined on M:
π(x) =KX
k=1wkπk(x),where wk>0 andKX
k=1wk= 1.
Here, π(x) and πk(x) are probability density functions defined on M, with πk(x) having
support only on Mk. In other words, Xis drawn from Mkwith probability wk. Next,
we discuss how data are sampled from πkon each Mk. The product manifold assumption
suggests that all points on Mkcan be represented as X=Tk(ϕ, ψ), where ϕ∈ N s,kand
ψ∈ N v,k. Thus, it suffices to consider the probability distribution of ϕandψonNs,kand
Nv,k. We sample independent random variables ϕ∈ N s,kandψ∈ N v,kas follows:
ϕ∼πs
k(ϕ) and ψ∼πv
k(ψ).
9

Then, we set X=Tk(ϕ, ψ). For simplicity, we assume that πv
kis a uniform distribution on
Nv,k. The product manifold assumption also provides a straightforward way to model the
sampling process of augmented data X′given a data point X. Given X=Tk(ϕ, ψ)∈ M k,
we assume that the augmented data X′=Tk(ϕ, ψ′), where ψ′is another independent random
variable drawn from πv
konNv,k. In other words, given X=Tk(ϕ, ψ)∈ M k, we randomly
sample the augmented data point from the fiber M(ϕ) ={x∈ M k:x=Tk(ϕ, ψ), ψ∈ N v,k}.
2.2 Linearly Separable Representation
Representation learning aims to learn a mapping Θ : M → RSthat enhances the perfor-
mance of downstream analyses, including clustering, classification, and regression. In this
paper, we focus solely on classification as the downstream task. In a classification task, our
goal is to train a classifier H:M → {− 1,1}that predicts the true label H∗:M → {− 1,1},
where −1 and 1 denote the two possible binary label values. Among the simplest and most
commonly used classifiers is the linear classifier:
Hw,θ(x) =

1 wTx > ζ
−1wTx≤ζ,
where w∈RDrepresents the weight vector and ζ∈Ris a scalar threshold. Various
algorithms have been proposed in the literature to train a linear classifier, such as logistic
regression, linear discriminant analysis, and support vector machines (Hastie et al., 2009). A
linear classifier can achieve 100% accuracy when the sets M+(H∗) ={x∈ M :H∗(x) = 1}
andM−(H∗) ={x∈ M :H∗(x) =−1}are linearly separable in terms of their xvalues.
However, in practice, M+(H∗) and M−(H∗) are often not linearly separable due to their
complex shapes in high-dimensional space.
Through representation learning, our aim is to enhance the classifier trained by Θ( x),
making it more accurate than the classifier trained using x. Additionally, we aspire for
the data representation Θ( x) to be versatile, applicable across multiple classification labels.
Specifically, we address a collection of classification labels within the multi-manifold model
H∗={H∗:H∗(x)∈ {− 1,1}, H∗(x) =H∗(y),∀x, y∈ M k,1≤k≤K}.
10

In this definition, we enforce that the labels of data points within each subclass, i.e., manifold
Mk, are identical. As a result, H∗encompasses 2Kdistinct possible classification labels. Our
objective is to develop a data representation that enhances the classifier’s performance across
all classification tasks within H∗. For the purpose of this study, we concentrate on a linear
classifier and endeavor to construct a linearly separable representation. In particular, a data
representation Θ( x) is deemed linearly separable if, for any classification task H∗∈ H∗, a
weight vector wH∗∈RScan be found such that
sup
x∈M +(H∗)wT
H∗Θ(x)< inf
x∈M−(H∗)wT
H∗Θ(x).
Having introduced this definition, the natural inquiry arises: does a linearly separable rep-
resentation exist, and if so, how can we learn it from our observed data?
3 Classical graph Laplacian-based Method
To learn data representation on the multi-manifold, it is sufficient to find a way to separate
each individual manifold. A commonly used unsupervised method to learn individual man-
ifold structure is based on the spectral analysis of the graph Laplacian on a neighborhood
graph (Belkin and Niyogi, 2003; Coifman and Lafon, 2006). Let X1, . . . , X nbe independent
identically distributed samples drawn from the distribution π, which is introduced in Sec-
tion 2. Given the observed samples, we can construct a neighborhood graph by connecting
an edge between two sample points XiandXjif and only if ∥Xi−Xj∥ ≤r, and assigning
weights Wi,j=I(∥Xi−Xj∥ ≤r), where I(·) is the indicator function. With the neighborhood
graph introduced, we define the graph Laplacian matrix Las
Li,j=

P
i′̸=iWi,i′ifi=j
−Wi,j ifi̸=j.
Then, the first Seigenvectors (corresponding to the Ssmallest eigenvalues) of L(denoted
U1, . . . , U S) can form the data representations for X1, . . . , X n. Since these data representa-
tions can be used to separate manifolds, they have already been employed in various versions
11

of spectral clustering algorithms (Ng et al., 2001; Von Luxburg, 2007; Arias-Castro et al.,
2017; Garc´ ıa Trillos et al., 2021; Chen and Yang, 2021).
To understand why and when the graph Laplacian can help recover the multi-manifold
structure, we need to study the asymptotic behavior of L’s eigenvectors and introduce the
continuum level of the Laplacian operator. Specifically, we define the Laplacian operator on
Mkas
∆Mkθk=−1
πkdivMk(π2
k∇Mkθk),
where θk:Mk→Ris a function defined on Mk. After introducing Laplacian operator on
eachMk, we now define the tensorized Laplacian operator ∆ M
∆Mθ= (w1∆M1θ1, . . . , w K∆MKθK),
where θ:M → Ris a function defined on Mand can be written as θ= (θ1, . . . , θ K)
where each θkis defined on Mk. Since the operator ∆ Mis defined in a manifold-wise
fashion, the eigenfunctions of ∆ Monly has support on one manifold, i.e., the eigenfunctions
θk,lk(x) = θk
lk(x)/√wkifx∈ M kandθk,lk(x) = 0 if x /∈ M k, where θk
lk(x) is the lkth
eigenfunction of ∆ Mk. In particular, the first Keigenfunctions of ∆ Mhas the form θ(x) =
ckI(x∈ M k), where ckis some normalization constant and 1 ≤k≤K. In other words, the
structure information of different manifolds is mapped to different coordinates with the help
of these eigenfunctions. Because of this special property, the representation based on these
eigenfunctions can localize each manifold and thus lead to linearly separable representation.
It is also interesting to note that these eigenfunctions can capture the geometric information
within each manifold.
The primary reason behind the capability of the eigenvectors of Lto recover the multi-
manifold structure stems from the fact that the graph Laplacian provides a reliable approx-
imation of the Laplacian operator ∆ M, and the eigenvectors of Lconverge to the eigenfunc-
tions of ∆ M. To establish this convergence, we need to introduce the following assumption:
Assumption 1. We assume that the following conditions hold:
1. There exists a constant Cπ>1such that
1
Cπ≤πs
k(ϕ)≤Cπ,1≤k≤K;
12

2. The parameter ris chosen such that
2r <min{1, io,Γ−1/2, R/2},
where RandΓdenote the upper bounds of the reach and absolute values of sectional
curvatures, respectively, and i0is a lower bound on the injectivity radius.
These assumptions are commonly used in the analysis of the convergence of the spectrum
of the graph Laplacian (Calder and Garc´ ıa Trillos, 2022; Garc´ ıa Trillos et al., 2021). Given
Assumption 1, we can establish the convergence of the eigenvectors of L.
Theorem 1. If Assumption 1 holds and we assume r→0,
r≫logn
n1/d
and δ(M)> r, (3)
then with probability at least 1−4Kn−α, ifUsis normalized eigenvector of Lwith eigenvalue
λs(L), there is a normalized eigenfunction θsof∆Mwith eigenvalue λs(M)such that
∥Us−⃗θs∥L2(πn):=vuut1
nnX
i=1((Us(Xi)−θs(Xi))2→0,
where ⃗θs= (θs(X1), . . . , θ s(Xn))∈Rn.
The proof of Theorem 1 adopts the same variational method as in Burago et al. (2015);
Garc´ ıa Trillos et al. (2020); Calder and Garc´ ıa Trillos (2022); Garc´ ıa Trillos et al. (2021).
The detailed convergence rate of eigenfunctions can be found in Appendix. Theorem 1
shows that under certain conditions, including the main condition (3), the eigenvectors of
Lcan approximate the eigenfunctions of ∆ Mvery well and thus lead to linearly separable
representation. Can these conditions in (3) be relaxed? The lower bound condition for r
in (3) is sharp since the connectivity threshold of the random geometric graph is at order
(logn/n)1/d(Penrose, 2003). The other condition δ(M)> ris also a necessary condition for
separating different manifolds. To show this, we present the following example and theorem
to argue that the eigenvectors of Lcannot separate multi-manifold when δ(M)≪r.
Consider a simple example of two manifolds M=M1∪ M 2.M1andM2are defined
in the following way:
M1=n
(y,0) :y∈˜Mo
and M2=n
(y, zo) :y∈˜Mo
,
13

where ˜Mis ad-dimensional smooth and compact manifold embedded in RD−1, and zo∈Ris
a positive constant. This construction clearly shows that δ(M) =zo. The following theorem
shows that eigenvectors of Lconverge to eigenfunctions of ∆ ˜Minstead of ∆ M.
Theorem 2. Suppose w1=w2= 1/2, and π1(x)andπ2(x)are the uniform distribution
onM1andM2in above example. So we can write our observed data as Xi= (Yi, Zi)for
1≤i≤n, where Yi∈RD−1is drawn from a uniform distribution on ˜MandP(Zi=zo) =
P(Zi= 0) = 1 /2. If Assumption 1 holds and we assume r→0,
r≫logn
n1/d
and δ(M)≪r,
then with probability at least 1−Cn−2for some constant C, ifUsis normalized eigenvector
ofLwith sth eigenvalue, there is a normalized eigenfunction θsof∆˜Mwith sth eigenvalue
such that
∥Us−⃗θs∥L2(πn)→0,
where ⃗θs= (θs(Y1), . . . , θ s(Yn))∈Rn.
As⃗θsdepends solely on Y1, . . . , Y nand not on Z1, . . . , Z n, Theorem 2 suggests that the
eigenvectors of Lcannot effectively distinguish between M1andM2, thereby failing to
provide a linearly separable representation when δ(M)≪r. The combined implications of
Theorem 1 and 2 imply that the classical Laplacian-based method necessitates well-separated
manifolds in order to learn a linearly separable representation, meaning that the minimum
distance between manifolds must be sufficiently large:
δ(M)≫logn
n1/d
.
While this minimum distance requirement optimally applies to the classical graph Laplacian-
based method, it naturally raises the question of whether alternative methods can effectively
separate closely situated manifolds.
We investigate the information-theoretic lower bound for separating manifolds to answer
this question. Following a similar strategy in Mossel et al. (2015), we address a simpler
question: what is the smallest distance between manifolds that enables us to distinguish
14

whether our observed data is drawn from one or two manifolds? Specifically, we consider
the following hypothesis testing problem:
H0:M=M0 v.s.H1:M=M1∪ M 2. (4)
HereM0,M1, and M2are smooth and compact d-dimensional manifolds such that the
distance between M1andM2isδ(M)>0. In other words, under the null hypothesis, the
data is drawn from a single manifold, while under the alternative hypothesis, it is drawn
from a union of two manifolds. Testing hypothesis in (4) is a simpler problem than con-
structing linear separable representation because we can distinguish H0fromH1if we can
linearly separate M1andM2. To detect the above hypothesis, we can consider a test
T: (X1, . . . , X n)→ {0,1}such that we reject the null hypothesis if T= 1. A test Tis called
α-level test if P0(T= 1)≤αwhere P0is the probability measure under H0. The following
theorem characterizes the lower bound for separating manifolds.
Theorem 3. For any α-level test T(X1, . . . , X n), there exists an instance where
δ(M)≥blogn
n1/d
,
for some small enough constant b >0, such that the type II error of this test converges to
1−α.
This theorem demonstrates that any method is fundamentally limited in its ability to
separate manifolds when the minimum distance requirement is not met. Combining this
result with Theorem 1, we observe that the optimal rate of linear separation capacity is
given by
δ(M)≍logn
n1/d
.
While the classical graph Laplacian-based method can achieve this optimal rate, a natural
question arises: Can we uncover additional data structure and relax this minimum distance
requirement by extracting more information from the data?
15

4 Augmentation Invariant Manifold Learning
Besides the observed samples, we can also generate additional augmented data from the
observed data in various applications. For instance, cropping, rotation, colorization, and
scaling can produce new images from the original images (Shorten and Khoshgoftaar, 2019).
The augmented data is treated as an equivalent yet distinct version of the original data, of-
fering supplementary information beyond the observed data. In recent years, self-supervised
representation learning methods, encompassing both contrastive and non-contrastive ap-
proaches, have been introduced to learn data representations by harnessing this equivalent
relationship among augmented data (Chen et al., 2020b; Grill et al., 2020; Tian et al., 2020a;
Chen and He, 2021; Zbontar et al., 2021; Wang, 2022a). The data augmentation invariant
representations learned through these methods can enhance downstream analysis.
To leverage augmented data, existing self-supervised representation learning methods
aim to learn a data representation that is invariant to augmented data, i.e.,
Θ(Xi)≈Θ(X′
i),
where X′
iis a data point randomly generated by applying data augmentation techniques
toXi. Specifically, augmentation invariant manifold learning has been recently introduced
to learn data representation by capturing the geometric structure of the manifold and the
invariance property of augmented data (Wang, 2022a). To elaborate further, augmentation
invariant manifold learning can be formulated as an stochastic optimization algorithm and
the loss function on a small batch of samples S ⊂ { 1, . . . , n }is defined as
ˆℓ(β) =X
i,j∈SWi,j∥Θβ(X′
i)−Θβ(X′′
j)∥2+λ1X
i∈S∥Θβ(X′
i)−Θβ(X′′
i)∥2+λ2R(Θβ),(5)
where X′
iandX′′
iare independent augmented copies of Xi,Wi,jrepresents the weights
between X′
iandX′′
j, andR(Θβ) is a regularization term enforcing an orthonormal represen-
tation. In the above loss function, the first term corresponds to a computationally efficient
version of the graph Laplacian, while the second term aims to capture the similarity between
augmented data. The detailed algorithm of augmentation invariant manifold learning can
be found in Algorithm 1 in Appendix.
16

Wang (2022a) demonstrated that preserving the similarity of augmented data is equiva-
lent to incorporating weights between augmented data of two samples. From this perspective,
an equivalent form of augmentation invariant manifold learning in Algorithm 1 follows a sim-
ilar procedure to the classical Laplacian-based method, but assesses the similarity between
two samples using the average of weights between their augmented data:
¯Wi,j=E