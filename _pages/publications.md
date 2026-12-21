---
permalink: /pub/
title: "Publications"
excerpt: ""
author_profile: true
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

# <span class="lang-en">Publications</span><span class="lang-zh">论文发表</span>

<div class="pub-toolbar">
  <div class="pub-note">
    <span class="lang-en">* denotes Equal Contribution. † denotes Corresponding Author.</span>
    <span class="lang-zh">* 表示同等贡献。† 表示通讯作者。</span>
  </div>
  <div class="pub-actions">
    <a class="pub-action scholar_url" href="https://scholar.google.com/citations?user=qG5_O40AAAAJ"><i class="fas fa-graduation-cap"></i> Google Scholar</a>
    <span class="pub-action"><i class="ai ai-google-scholar"></i> <span id="total_cit">...</span> citations</span>
    <span class="pub-action"><i class="ai ai-google-scholar"></i> h-index <span id="h_index">...</span></span>
    <span class="pub-action"><i class="ai ai-google-scholar"></i> <span id="first_cit">...</span> <span class="lang-en">(co-)first-author citations</span><span class="lang-zh">（共同）一作引用</span></span>
    <a class="pub-action pub-action-primary" href="{{ '/#-publications' | relative_url }}"><span class="lang-en">Selected Publications</span><span class="lang-zh">代表性论文</span></a>
  </div>
</div>


<div class="pub-year-title">2026</div>

<div class="pub-list">
  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2604.01687">CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification</a><br>
    <span class="pub-me">Hanrong Zhang</span>*, Shicheng Fan*, Henry Peng Zou, Yankai Chen†, Zhenting Wang, Jiayu Zhou, Chengze Li, Wei-Chieh Huang, Yifei Yao, Kening Zheng, Xue Liu, Xiaoxiao Li, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">COLM 2026</span><a class="pub-link pub-link--icon" href="https://zhang-henry.github.io/CoEvoSkills/" title="Project website" aria-label="Project website"><i class="fas fa-globe" aria-hidden="true"></i></a><a class="pub-link pub-link--icon" href="https://github.com/Zhang-Henry/CoEvoSkills" title="Code" aria-label="Code"><i class="fab fa-github" aria-hidden="true"></i></a><span class="show_paper_citations" data="qG5_O40AAAAJ:JV2RwH3_ST0C"></span>{% include pubmeta.html key="coevoskills" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://openreview.net/forum?id=e7wLoKZq45">Mobile Skills Bench: Benchmarking Long-Horizon Interactive Mobile Agents with Multimodal Skills under Hybrid Execution</a><br>
    <span class="pub-me">Hanrong Zhang</span>, Tianyi Wang, Junwei Yuan, Ning Gao, Wudi Wang, Qiushi Sun, William Ren, Ray Chen Zheng, Hao Xu, Shen Guan, Lan Luo, Philip S. Yu, Yuan Li<br>
    <div class="pub-link-row"><span class="pub-venue">ICLR 2027</span>{% include pubmeta.html key="msb" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a>ToolTurn: Graph-Guided Data Synthesis for Multi-Turn Tool Learning with Verifiable Rewards</a><br>
    <span class="pub-me">Hanrong Zhang</span>*, Jiayu Zhou*, Chengze Li, Yu Li, Zhaorun Chen, Haiwen Hong, Longtao Huang, Hui Xue, Dehai Min, Langzhou He, Lichao Sun, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE BigData 2026</span>{% include pubmeta.html key="toolturn" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://www.preprints.org/manuscript/202611.2754">Scaling LLM Agent Learning with Data Synthesis: A Comprehensive Survey</a><br>
    <span class="pub-me">Hanrong Zhang</span>*, Yankai Chen*†, Shicheng Fan, Dehai Min, Shaowen Chen, Huanhuan Ma, Zhaofen Wu, Jie Yang, Bowei He, Jikun Kang, Kening Zheng, Xi Chen, Chunyu Miao, Fulin Lin, Wei-Chieh Huang, Jiayu Zhou, Haolun Wu, Liancheng Fang, Hong Kang, Langzhou He, Henry Peng Zou, Chengze Li, Jialong Wu, Haiwen Hong, Zhaorun Chen, Hanjun Luo, Linghe Kong, Hongwei Wang, Philip S. Yu, Xue Liu<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span><span class="show_paper_citations" data="qG5_O40AAAAJ:HoB7MX3m0LUC"></span>{% include pubmeta.html key="datasynthsurvey" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2611.00544">Skill++: Towards Lifelong Agents via Routing-Aware Skill Refinement</a><br>
    <span class="pub-me">Hanrong Zhang</span>, Minghao Liang, Jiawei Wu, Yankai Chen, Shicheng Fan, Zhiwei Liu, Enze Ma, Junwei Yuan, Tianyi Wang, Dehai Min, Kening Zheng, Xue Liu, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span>{% include pubmeta.html key="skillpp" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2604.12285">GAM: Hierarchical Graph-based Agentic Memory for LLM Agents</a><br>
    Zhaofen Wu*, <span class="pub-me">Hanrong Zhang</span>*†, Fulin Lin, Wujiang Xu, Xinran Xu, Yankai Chen, Henry Peng Zou, Shaowen Chen, Weizhi Zhang, Xue Liu, Philip S. Yu, Hongwei Wang†<br>
    <div class="pub-link-row"><span class="pub-venue">ACL 2026; ICLR 2026 Workshop</span><span class="pub-tag oral">Oral</span><span class="show_paper_citations" data="qG5_O40AAAAJ:fPk4N6BV_jEC"></span>{% include pubmeta.html key="gam" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2508.17320">AdaptiveK: Complexity-Driven Sparse Autoencoders for Interpretable Language Model Representations</a><br>
    Yifei Yao, <span class="pub-me">Hanrong Zhang</span>, Mengnan Du<br>
    <div class="pub-link-row"><span class="pub-venue">ACL 2026</span><span class="show_paper_citations" data="qG5_O40AAAAJ:3s1wT3WcHBgC"></span>{% include pubmeta.html key="adaptivek" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://openreview.net/forum?id=M30F2071sz">Dr. Claw: An AI Scientist Workspace for Vibe Research</a><br>
    Dingjie Song, <span class="pub-me">Hanrong Zhang</span>, Dawei Liu, Yixin Liu, Zongxia Li, Zhengqing Yuan, Siqi Zhang, Henry Peng Zou, Zhiling Yan, Yuxuan Zhang, Yanfang Ye, Philip S. Yu, Lichao Sun<br>
    <div class="pub-link-row"><span class="pub-venue">EMNLP 2026</span><a class="pub-link pub-link--icon" href="https://github.com/OpenLAIR/dr-claw" title="Code" aria-label="Code"><i class="fab fa-github" aria-hidden="true"></i></a><span class="show_paper_citations" data="qG5_O40AAAAJ:EUQCXRtRnyEC"></span>{% include pubmeta.html key="drclaw" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/pdf/2605.30089v1">Distributionally Robust Set Representation Learning Under Inference-Time Element Corruption</a><br>
    Yankai Chen, <span class="pub-me">Hanrong Zhang</span>, Bowei He, Philip S. Yu, Xue Liu<br>
    <div class="pub-link-row"><span class="pub-venue">ICML 2026</span><span class="show_paper_citations" data="qG5_O40AAAAJ:2P1L_qKh6hAC"></span>{% include pubmeta.html key="drsrl" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2609.01662">Not All Agreement Counts as Corroboration: Provenance-Conserving Multi-View Fusion for Typed Action Admission in Human-Robot Collaboration</a><br>
    Zekai Jin, <span class="pub-me">Hanrong Zhang</span>, Yihong Tang, Fei Hu, Zhen Dong, Yi Shao<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span>{% include pubmeta.html key="notallagreement" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2606.06741">OpenSkill: Open-World Self-Evolution for LLM Agents</a><br>
    Zhiling Yan, Dingjie Song, <span class="pub-me">Hanrong Zhang</span>, Wei Liang, Yuxuan Zhang, Yutong Dai, Lifang He, Philip S. Yu, Ran Xu, Xiang Li, Lichao Sun<br>
    <div class="pub-link-row"><span class="pub-venue">EMNLP 2026</span><a class="pub-link pub-link--icon" href="https://github.com/OpenLAIR/OpenSkill" title="Code" aria-label="Code"><i class="fab fa-github" aria-hidden="true"></i></a><span class="show_paper_citations" data="qG5_O40AAAAJ:pqnbT2bcN3wC"></span>{% include pubmeta.html key="openskill" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2605.20956">A Deployment Audit of Release-Side Risk in Conformal Triage under Prevalence Shift</a><br>
    Chengze Li, Xiao Liu, <span class="pub-me">Hanrong Zhang</span>, Haiyang Peng, Yanghao Ruan, Huanhuan Ma, Chunyu Miao, Qichao Zhou, Xiangrong Qi, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">15th Symposium on Conformal and Probabilistic Prediction with Applications</span><span class="pub-tag oral">Oral</span><span class="show_paper_citations" data="qG5_O40AAAAJ:lSLTfruPkqcC"></span>{% include pubmeta.html key="conformaltriage" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://openreview.net/forum?id=jD0sBMOSeK">Beyond Math and Code: Lightweight Corpus-Grounded Process Rewards for Factual Question Answering</a><br>
    Shicheng Fan, Haochang Hao, Dehai Min, Weihao Liu, <span class="pub-me">Hanrong Zhang</span>, Lingwei Wei, Henry Peng Zou, Chengquan Guo, Jie Yang, Honghui Bao, Zhiwei Liu, Lu Cheng, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">ICLR 2027</span>{% include pubmeta.html key="beyondmath" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2604.00892">When Users Change Their Mind: Evaluating Interruptible Agents in Long-Horizon Web Navigation</a><br>
    Henry Peng Zou, Chunyu Miao, Wei-Chieh Huang, Yankai Chen, Yue Zhou, <span class="pub-me">Hanrong Zhang</span>, Yaozu Wu, Liancheng Fang, Zhengyao Gu, Zhen Zhang, Kening Zheng, Fangxin Wang, Yi Nian, Shanghao Li, Wenzhe Fan, Langzhou He, Weizhi Zhang, Xue Liu, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span><span class="show_paper_citations" data="qG5_O40AAAAJ:blknAaTinKkC"></span>{% include pubmeta.html key="interruptible" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2605.22222">ARC-STAR: Auditable Post-Hoc Correction for PDE Foundation Models</a><br>
    Chengze Li, Lingwei Wei, Li Sun, Hongbo Lv, Jie Yang, <span class="pub-me">Hanrong Zhang</span>, Kening Zheng, Wei-Chieh Huang, Enze Ma, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span><span class="show_paper_citations" data="qG5_O40AAAAJ:RYcK_YlVTxYC"></span>{% include pubmeta.html key="arcstar" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://openreview.net/pdf?id=eR1Sf3hCq5">Perceive-to-Reason: Decoupling Perception and Reasoning for Fine-Grained Visual Reasoning</a><br>
    Hongxing Li, Xiufeng Huang, Dingming Li, Wenjing Jiang, Zixuan Wang, Haolei Xu, <span class="pub-me">Hanrong Zhang</span>, Haiwen Hong, Weiming Lu, Yongliang Shen<br>
    <div class="pub-link-row"><span class="pub-venue">AAAI 2027</span>{% include pubmeta.html key="perceive2reason" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2610.20926">SkillNEO: Non-Elitist Evolutionary Optimization of Agent Skills</a><br>
    Enze Ma, Chunyu Miao, Yankai Chen, Jie Yang, Liancheng Fang, Kening Zheng, <span class="pub-me">Hanrong Zhang</span>, Muyao Xu, Xinle Yu, Chengze Li, Wei-Chieh Huang, Ziwei Ren, Yunhao Du, Zhixiang Shen, Xue Liu, Philip S. Yu, Zhen Wang<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span>{% include pubmeta.html key="skillneo" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2608.15008">Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents</a><br>
    Wei-Chieh Huang, Weizhi Zhang, Yuchen Wu, Yankai Chen, Eric Hanchen Jiang, Wooseong Yang, Yiwei Yang, Henry Peng Zou, <span class="pub-me">Hanrong Zhang</span>, Ying Nian Wu, Haolun Wu, Kai-Wei Chang, Philip S. Yu, Xue Liu, Aylin Caliskan<br>
    <div class="pub-link-row"><span class="pub-venue">NeurIPS 2026</span><a class="pub-link" href="https://www.catalyzex.com/paper/arxiv:2608.15008/code">Request Code</a><span class="show_paper_citations" data="qG5_O40AAAAJ:pyW8ca7W8N0C"></span>{% include pubmeta.html key="harnessmemory" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2604.03592">Unveiling Language Routing Isolation in Multilingual MoE Models for Interpretable Subnetwork Adaptation</a><br>
    Kening Zheng, Wei-Chieh Huang, Jiahao Huo, Zhonghao Li, Henry Peng Zou, Yibo Yan, Xin Zou, Jungang Li, <span class="pub-me">Hanrong Zhang</span>, Xuming Hu, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">EMNLP 2026</span><span class="show_paper_citations" data="qG5_O40AAAAJ:NMxIlDl6LWMC"></span>{% include pubmeta.html key="moerouting" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://openreview.net/forum?id=GYEZL0GbjT">AutoCRAT: Within-trajectory Joint Control of Stochasticity and Compute for LLM Reasoning</a><br>
    Hanjun Luo, Qiushi Liu, Jingya Zhang, Haihong Pang, Jiaheng Wen, Yifei Ma, Yu Yao, Chengxi Zhang, <span class="pub-me">Hanrong Zhang</span>, Yankai Chen, Hanan Salam<br>
    <div class="pub-link-row"><span class="pub-venue">EMNLP 2026</span><span class="show_paper_citations" data="qG5_O40AAAAJ:_xSYboBqXhAC"></span>{% include pubmeta.html key="autocrat" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2505.00753">LLM-Based Human-Agent Collaboration and Interaction Systems: A Survey</a><br>
    Henry Peng Zou, Wei-Chieh Huang, Yaozu Wu, Jizhou Guo, Yankai Chen, Chunyu Miao, Hoang Nguyen, Yue Zhou, Weizhi Zhang, Liancheng Fang, <span class="pub-me">Hanrong Zhang</span>, Fangxin Wang, Pengfei Zhang, Huacan Wang, Langzhou He, Yangning Li, Dongyuan Li, Renhe Jiang, Xue Liu, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">ACL 2026</span><a class="pub-link pub-link--icon" href="https://github.com/HenryPengZou/Awesome-Human-Agent-Collaboration-Interaction-Systems" title="Project website" aria-label="Project website"><i class="fas fa-globe" aria-hidden="true"></i></a><span class="show_paper_citations" data="qG5_O40AAAAJ:maZDTaKrznsC"></span>{% include pubmeta.html key="hacsurvey" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://openreview.net/pdf?id=20Uq8TMRek">Babel-Eval: Evaluating LLM Robustness to Code-Mixing &amp; Expression Barriers for Migrant-Worker Service Access</a><br>
    Hanjun Luo, Jiaheng Wen, Huaye Zeng, Feiyang Wu, Chengxi Zhang, Junting Mao, Haobo Zhang, Yuhan Lu, Zhimu Huang, Yingbin Jin, <span class="pub-me">Hanrong Zhang</span>, Richeng Xuan, Jialin Li, Jiang Li, Hanan Salam<br>
    <div class="pub-link-row"><span class="pub-venue">AAAI 2027</span>{% include pubmeta.html key="babeleval" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2609.33295">TraceDance: An Automated System for Building Agent Behavior Benchmarks from Real-World Agent Deployment Traces</a><br>
    Dehai Min, Daoan Zhang, Yiming Zeng, Huayi Zhang, Ziyi Chen, Yan Zhang, Qinbo Bai, Mengyuan Chao, Jing Ning, Qiyue Hua, Huiyi Chen, <span class="pub-me">Hanrong Zhang</span>, Henry Peng Zou, Jie Yang, Wei Xu, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">ICLR 2027</span><a class="pub-link pub-link--icon" href="https://zhishanq.github.io/TraceDance/" title="Project website" aria-label="Project website"><i class="fas fa-globe" aria-hidden="true"></i></a>{% include pubmeta.html key="tracedance" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2602.06052">A Survey of Agent Memory in the Second Half: Towards Self-Evolving and Long-Horizon Agents</a><br>
    Wei-Chieh Huang, Weizhi Zhang, Yueqing Liang, Yuanchen Bei, Yankai Chen, Tao Feng, Xinyu Pan, Zhen Tan, Yu Wang, Tianxin Wei, Shanglin Wu, Ruiyao Xu, Liangwei Yang, Rui Yang, Wooseong Yang, Chin-Yuan Yeh, <span class="pub-me">Hanrong Zhang (core contributor)</span>, Haozhen Zhang, Siqi Zhu, Henry Peng Zou, Wanjia Zhao, Song Wang, Wujiang Xu, Zixuan Ke, Zheng Hui, Dawei Li, Yaozu Wu, Langzhou He, Chen Wang, Xiongxiao Xu, Baixiang Huang, Juntao Tan, Shelby Heinecke, Huan Wang, Caiming Xiong, Ahmed A. Metwally, Jun Yan, Chen-Yu Lee, Hanqing Zeng, Yinglong Xia, Xiaokai Wei, Ali Payani, Yu Wang, Haitong Ma, Wenya Wang, Chenguang Wang, Yu Zhang, Xin Wang, Yongfeng Zhang, Jiaxuan You, Hanghang Tong, Xiao Luo, Xue Liu, Yizhou Sun, Wei Wang, Julian McAuley, James Zou, Jiawei Han, Philip S. Yu, Kai Shu<br>
    <div class="pub-link-row"><span class="pub-venue">TMLR</span><span class="show_paper_citations" data="qG5_O40AAAAJ:f2IySw72cVMC"></span>{% include pubmeta.html key="agentmemsurvey" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://github.com/TROUBADOUR000/Awesome-Agentic-Time-Series">The Landscape of Agentic Time Series Systems: Architectures, Reliability, and Frontiers</a><br>
    Yifan Hu, Jie Yang, Xilin Dai, Wanxu Cai, Kuiye Ding, Yuante Li, Qinghua Liu, Enze Ma, Zhiyuan Qu, Yixin Wang, Binyan Xu, Kexin Zhang, Peiyuan Liu, Zhijian Xu, Guibin Zhang, Yujin Tang, Yanwei Yue, Kening Zheng, Chengze Li, <span class="pub-me">Hanrong Zhang</span>, Haoyan Xu, Naiqi Li, Tao Dai, Dawei Cheng, John Paparrizos, Kaize Ding, Tian Zhou, Qiang Xu, Shu-tao Xia, Shirui Pan, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">TMLR</span><span class="show_paper_citations" data="qG5_O40AAAAJ:SeFeTyx0c_EC"></span>{% include pubmeta.html key="agenticts" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <strong>JARVIS-Bench: Benchmarking Personal Intelligence Agents on Long-Horizon Real-User Daily Traces</strong><br>
    Weizhi Zhang, Wei-Chieh Huang, Yueqing Liang, Liwei Jiang, Zhengxiang Wang, Liangwei Yang, Zechen Li, Yuchen Wu, Haozhen Zhang, Yu Wang, Yuanchen Bei, Yue Zhou, Siqi Zhu, Henry Peng Zou, Jiahong Liu, Xinni Zhang, Paul Martin, Joseph Marvin Imperial, Yuyang Luo, Xiongxiao Xu, Baixiang Huang, Shanglin Wu, Lucas Resck, Yibo Wang, Yuqing Liu, Langzhou He, Chengze Li, Yuxin Tian, Kening Zheng, Enze Ma, Boi Huynh, Zheng Hui, Rui Yang, Tao Feng, Jie Yang, Shanghao Li, Haoran Wang, Wooseong Yang, <span class="pub-me">Hanrong Zhang</span>, Huanhuan Ma, Daye Yoon, Yaozu Wu, Shikan Lian, Xiaoqian Ruan, Fangxin Wang, Hyeonjeong Park, Hins Hu, Wenzhe Fan, Chen Wang, Yifan Gu, Dongyuan Li, Song Wang, Aylin Caliskan, Jindong Wang, Xiao Luo, Yankai Chen, Kai Shu, Xue Liu, Philip S. Yu<br>
    <div class="pub-link-row"><span class="pub-venue">NeurIPS 2026</span>{% include pubmeta.html key="jarvisbench" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2610.19366">Seeing, Maintaining, and Learning: The Evolution of Multimodal Agent Memory</a><br>
    Minghao Guo, Qingyue Jiao, Xiujin Liu, Jianhong Pang, Ruimeng Yang, Naihao Xu, Liwei Che, Haochen Xue, Ziqi Wang, Xinying Cai, Jiaxuan Luo, Jiaxin Deng, Xuesong Ye, Jintao Qu, Wenyao Gao, Jingwen Gu, Chenyang Zhao, Shichun Liu, Guibin Zhang, Zefang Liu, Siyin Wang, Wujiang Xu, Danrui Li, Zeru Shi, Woongyeong Yeo, Shuang Liu, Wei-Chieh Huang, Weizhi Zhang, Tianyu Yang, Kangsan Kim, Yebowen Hu, Bowen Wen, Bowen Jiang, Haohao Su, Ming Yin, Sheldon Yu, Mian Zhang, Yuyan Chen, <span class="pub-me">Hanrong Zhang</span>, Kai Mei, Zihao Zhang, Mingyu Jin, Xi Zhu, Hengyi Wang, Tianxin Wei, Linyong Nan, Zhenwen Liang, Zhendong Chu, Ziqi Huang, Yongye Su, Sixun Dong, Shujian Liu, Kaiqu Liang, Jiaojiao Han, Zhaoye Fei, Kun Wang, Shihan Dou, Zhichun Guo, Xingjian Diao, Zeqi Gu, Heng Wang, Tao Feng, Cheng Qian, Hamid Palangi, Silei Xu, Xi Yun, Yi Zhu, Shilong Liu, Qingsong Wen, Sung Ju Hwang, Zuxuan Wu, Yu-Gang Jiang, Yiyu Shi, Dimitris N. Metaxas, Jiaxuan You, Julian McAuley, Mengdi Wang, Jiawei Han, Philip S. Yu, Ziyi Ye<br>
    <div class="pub-link-row"><span class="pub-venue">Preprint</span>{% include pubmeta.html key="mmagentmemory" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2611.34232">OS-Omni: Benchmarking Generalist Computer-Using Agents on Long-Horizon Workflows Across Platforms</a><br>
    Hui Shen*, Yunta Hsieh*, Jianing Ma*, Zhuoran Yin*, Zhuhan Bao*, Ziyuan Liu*, Qi Han*, Xiuqi Xu*, ..., <span class="pub-me">Hanrong Zhang</span>, ..., Qiushi Sun†, Mi Zhang, Ping Luo, Wenhu Chen, Ngai Wong<br>
    <div class="pub-link-row"><span class="pub-venue">NeurIPS 2026</span><a class="pub-link pub-link--icon" href="https://os-copilot.github.io" title="Project website" aria-label="Project website"><i class="fas fa-globe" aria-hidden="true"></i></a><a class="pub-link pub-link--icon" href="https://github.com/OS-Copilot/OS-Omni" title="Code" aria-label="Code"><i class="fab fa-github" aria-hidden="true"></i></a>{% include pubmeta.html key="osomni" %}</div>
  </div></div>
</div>

<div class="pub-year-title">2025</div>

<div class="pub-list">
  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2410.02644">Agent Security Bench (ASB): Formalizing and Benchmarking Attacks and Defenses in LLM-based Agents</a><br>
    <span class="pub-me">Hanrong Zhang</span>, Jingyuan Huang, Kai Mei, Yifei Yao, Zhenting Wang, Chenlu Zhan, Hongwei Wang, Yongfeng Zhang<br>
    <div class="pub-link-row"><span class="pub-venue">ICLR 2025</span><a class="pub-link pub-link--icon" href="https://luckfort.github.io/ASBench/" title="Project website" aria-label="Project website"><i class="fas fa-globe" aria-hidden="true"></i></a><a class="pub-link pub-link--icon" href="https://github.com/agiresearch/ASB" title="Code" aria-label="Code"><i class="fab fa-github" aria-hidden="true"></i></a><span class="show_paper_citations" data="qG5_O40AAAAJ:hqOjcs7Dif8C"></span>{% include pubmeta.html key="asb" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/abs/2405.14672">Invisible Backdoor Attack against Self-supervised Learning</a><br>
    <span class="pub-me">Hanrong Zhang</span>*, Zhenting Wang*, Boheng Li, Fulin Lin, Tingxu Han, Mingyu Jin, Chenlu Zhan, Mengnan Du, Hongwei Wang†, Shiqing Ma<br>
    <div class="pub-link-row"><span class="pub-venue">CVPR 2025</span><a class="pub-link pub-link--icon" href="https://github.com/Zhang-Henry/INACTIVE" title="Code" aria-label="Code"><i class="fab fa-github" aria-hidden="true"></i></a><span class="show_paper_citations" data="qG5_O40AAAAJ:GnPB-g6toBAC"></span>{% include pubmeta.html key="inactive" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://arxiv.org/pdf/2501.09525">Class Incremental Fault Diagnosis under Limited Fault Data via Supervised Contrastive Knowledge Distillation</a><br>
    <span class="pub-me">Hanrong Zhang</span>, Yifei Yao, Zixuan Wang, Jiayuan Su, Mengxuan Li, Peng Peng, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE Transactions on Industrial Informatics</span><span class="pub-tag if">IF=12.3</span><span class="pub-tag sci">SCI Q1 Top</span><span class="show_paper_citations" data="qG5_O40AAAAJ:4DMP91E08xMC"></span>{% include pubmeta.html key="cifd" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://doi.org/10.1109/CSCWD64889.2025.11033333">Industrial Data Synthesis Framework for Fault Diagnosis Using Diffusion and Flow-Based Models</a><br>
    Shuting Tao, Xiangming Meng, <span class="pub-me">Hanrong Zhang</span>, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE CSCWD 2025</span><span class="show_paper_citations" data="qG5_O40AAAAJ:M3ejUd6NZC8C"></span>{% include pubmeta.html key="idsynth" %}</div>
  </div></div>
</div>

<div class="pub-year-title">2024</div>

<div class="pub-list">
  <div class="pub-item"><div class="pub-content">
    <a href="https://ieeexplore.ieee.org/abstract/document/10510599">Generalized Out-of-distribution Fault Diagnosis (GOOFD) via Internal Contrastive Learning</a><br>
    Xingyue Wang*, <span class="pub-me">Hanrong Zhang</span>*, Xinlong Qiao, Ke Ma, Shuting Tao, Peng Peng, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE Transactions on Industrial Informatics</span><span class="pub-tag if">IF=12.3</span><span class="pub-tag sci">SCI Q1 Top</span><span class="show_paper_citations" data="qG5_O40AAAAJ:4TOpqqG69KYC"></span>{% include pubmeta.html key="goofd" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://ieeexplore.ieee.org/document/11554906">From Uncertainty to Clarity: Uncertainty-Guided Class-Incremental Learning for Limited Biomedical Samples via Semantic Expansion</a><br>
    Yifei Yao*, <span class="pub-me">Hanrong Zhang</span>*, Fulin Lin*, Ziyan Jin, Xiaoxiao Li, Hongwei Wang, Ying Chi<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE Journal of Biomedical and Health Informatics</span><span class="pub-tag if">IF=7.7</span><span class="pub-tag sci">SCI Q1</span><span class="show_paper_citations" data="qG5_O40AAAAJ:4OULZ7Gr8RgC"></span>{% include pubmeta.html key="uncertainty" %}</div>
  </div></div>
</div>

<div class="pub-year-title">2023</div>

<div class="pub-list">
  <div class="pub-item"><div class="pub-content">
    <a href="https://link.springer.com/article/10.1007/s11761-023-00371-x">SAKA: an intelligent platform for semi-automated knowledge graph construction and application</a><br>
    <span class="pub-me">Hanrong Zhang</span>, Xinyue Wang, Jiabao Pan, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">Service Oriented Computing and Applications</span><span class="show_paper_citations" data="qG5_O40AAAAJ:d1gkVwhDpl0C"></span>{% include pubmeta.html key="saka" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://doi.org/10.1109/JSEN.2023.3270896">Imbalanced Chemical Process Fault Diagnosis Using Balancing GAN With Active Sample Selection</a><br>
    Peng Peng*, <span class="pub-me">Hanrong Zhang</span>*, Xinyue Wang, Wanqiu Huang, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE Sensors Journal</span><span class="pub-tag if">IF=4.3</span><span class="pub-tag sci">SCI Q1</span><span class="show_paper_citations" data="qG5_O40AAAAJ:ULOm3_A8WrAC"></span>{% include pubmeta.html key="balancinggan" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://doi.org/10.1109/CSCWD57460.2023.10152774">Multi-gate Mixture-of-Expert Combined with Synthetic Minority Over-sampling Technique for Multimode Imbalanced Fault Diagnosis</a><br>
    Wanqiu Huang, <span class="pub-me">Hanrong Zhang</span>, Peng Peng, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE CSCWD 2023</span><span class="pub-award"><span class="lang-en">Best Paper Award Finalist</span><span class="lang-zh">最佳论文提名</span></span><span class="show_paper_citations" data="qG5_O40AAAAJ:2osOgNQ5qMEC"></span>{% include pubmeta.html key="mmoe" %}</div>
  </div></div>

  <div class="pub-item"><div class="pub-content">
    <a href="https://conferences.miccai.org/2023/papers/169-Paper1588.html">Debiasing Medical Visual Question Answering via Counterfactual Training</a><br>
    Chenlu Zhan, Peng Peng, <span class="pub-me">Hanrong Zhang</span>, Haiyue Sun, Chunnan Shang, Tao Chen, Hongsen Wang, Gaoang Wang, Hongwei Wang<br>
    <div class="pub-link-row"><span class="pub-venue">MICCAI 2023</span><span class="show_paper_citations" data="qG5_O40AAAAJ:TFP_iSt0sucC"></span>{% include pubmeta.html key="debiasmvqa" %}</div>
  </div></div>
</div>

<div class="pub-year-title">2022</div>

<div class="pub-list">
  <div class="pub-item"><div class="pub-content">
    <a href="https://ieeexplore.ieee.org/abstract/document/10035077">An Intelligent System for Semantic Information Extraction and Knowledge Graph Construction from Multi-Type Data Sources</a><br>
    <span class="pub-me">Hanrong Zhang</span>, Xinyue Wang, Bo Qin, Hongwei Wang†<br>
    <div class="pub-link-row"><span class="pub-venue">IEEE ICEBE 2022</span><span class="show_paper_citations" data="qG5_O40AAAAJ:u5HHmVD_uO8C"></span>{% include pubmeta.html key="icebe" %}</div>
  </div></div>
</div>
