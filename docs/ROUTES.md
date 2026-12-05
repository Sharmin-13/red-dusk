# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 419 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 422 |
| message | `Command('start')` | `start` | 426 |
| message | `Reg.code` | `reg` | 466 |
| message | `Command('language')` | `language_command` | 492 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 497 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 506 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 509 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 512 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 518 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 523 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 529 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 535 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 542 |
| callback_query | `F.data == 'am_game'` | `am_game` | 551 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 558 |
| callback_query | `F.data == 'am_events'` | `am_events` | 563 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 569 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 575 |
| callback_query | `F.data == 'am_help'` | `am_help` | 581 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 592 |
| message | `Command('ping')` | `ping_cmd` | 599 |
| message | `Command('help')` | `helpm` | 608 |
| message | `F.text == '❓ راهنما'` | `helpm` | 608 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 621 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 658 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 668 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 676 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 682 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 686 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 708 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 725 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 732 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 751 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 765 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 772 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 785 |
| message | `P.missile_point` | `mp_do` | 790 |
| message | `P.missile_count` | `mc_do` | 798 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 830 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 838 |
| message | `P.march_src` | `march_src` | 850 |
| message | `P.march_dst` | `march_dst` | 857 |
| message | `P.march_hr` | `march_hr` | 864 |
| message | `P.march_forces` | `march_forces` | 872 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 916 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 922 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 926 |
| message | `P.tweet` | `tweet_do` | 932 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 956 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 961 |
| message | `P.add_role` | `role_do` | 965 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 979 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 986 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 992 |
| message | `P.tga` | `tga_do` | 996 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 1005 |
| message | `P.tga2` | `tga2_do` | 1009 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 1018 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1034 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1069 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1074 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1081 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1093 |
| message | `P.lq` | `lq_do` | 1098 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1107 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1113 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1121 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1126 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1135 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1144 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1151 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1159 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1165 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1171 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1177 |
| message | `A.opec_price` | `op_price` | 1182 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1195 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1213 |
| message | `A.shop_item` | `shop_save` | 1230 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1266 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1274 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1299 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1328 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1332 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1350 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1357 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1361 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1373 |
| message | `A.eval_` | `eval_do` | 1380 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1400 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1420 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1428 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1436 |
| message | `A.pr` | `pr_do` | 1441 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1454 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1465 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1475 |
| message | `A.pe` | `pe_do` | 1483 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1516 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1526 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1543 |
| message | `A.ue_state` | `ue_save` | 1554 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1575 |
| message | `A.inf` | `inf_do` | 1580 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1592 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1607 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1619 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1633 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1646 |
| message | `A.blv_state` | `blv_save` | 1652 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1668 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1680 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1696 |
| message | `A.cap` | `cap_do` | 1712 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1728 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1735 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1741 |
| message | `A.ab_name` | `ab_name` | 1746 |
| message | `A.ab_restype` | `ab_restype` | 1754 |
| message | `A.ab_per` | `ab_per` | 1760 |
| message | `A.ab_cost` | `ab_cost` | 1767 |
| message | `A.ab_max` | `ab_max` | 1774 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1785 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1792 |
| message | `A.sc` | `sc_do` | 1799 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1819 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1828 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1832 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1840 |
| message | `A.parl_state` | `ps_save` | 1845 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1861 |
| message | `A.reset_confirm` | `rs_do` | 1866 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1877 |
| message | `A.kick_confirm` | `kk_do` | 1882 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1891 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1896 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1900 |
| message | `A.mkey` | `mkey_do` | 1904 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1911 |
| message | `A.media` | `media_do` | 1916 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1925 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1929 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1935 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1945 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1951 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1955 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1967 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1972 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1977 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1987 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1991 |
| message | `A.slog` | `slog_do` | 1995 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 2006 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 2011 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 2015 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 2019 |
| message | `A.wipe_confirm` | `wa_do` | 2023 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 2031 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 2037 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 2085 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 2101 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 2104 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 2107 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 2110 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 2113 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 2117 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2133 |
| message | `A.modif_pct` | `mdf_save` | 2141 |
