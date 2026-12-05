# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 405 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 408 |
| message | `Command('start')` | `start` | 412 |
| message | `Reg.code` | `reg` | 452 |
| message | `Command('language')` | `language_command` | 478 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 483 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 492 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 495 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 498 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 504 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 509 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 515 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 521 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 528 |
| callback_query | `F.data == 'am_game'` | `am_game` | 537 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 544 |
| callback_query | `F.data == 'am_events'` | `am_events` | 549 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 555 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 561 |
| callback_query | `F.data == 'am_help'` | `am_help` | 567 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 578 |
| message | `Command('ping')` | `ping_cmd` | 585 |
| message | `Command('help')` | `helpm` | 594 |
| message | `F.text == '❓ راهنما'` | `helpm` | 594 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 607 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 644 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 654 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 662 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 668 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 672 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 694 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 711 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 718 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 737 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 751 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 758 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 771 |
| message | `P.missile_point` | `mp_do` | 776 |
| message | `P.missile_count` | `mc_do` | 784 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 816 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 824 |
| message | `P.march_src` | `march_src` | 836 |
| message | `P.march_dst` | `march_dst` | 843 |
| message | `P.march_hr` | `march_hr` | 850 |
| message | `P.march_forces` | `march_forces` | 858 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 902 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 908 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 912 |
| message | `P.tweet` | `tweet_do` | 918 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 942 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 947 |
| message | `P.add_role` | `role_do` | 951 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 965 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 972 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 978 |
| message | `P.tga` | `tga_do` | 982 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 991 |
| message | `P.tga2` | `tga2_do` | 995 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 1004 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1020 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1055 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1060 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1067 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1079 |
| message | `P.lq` | `lq_do` | 1084 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1093 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1099 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1107 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1112 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1121 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1130 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1137 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1145 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1151 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1157 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1163 |
| message | `A.opec_price` | `op_price` | 1168 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1181 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1199 |
| message | `A.shop_item` | `shop_save` | 1216 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1252 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1260 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1285 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1314 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1318 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1336 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1343 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1347 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1359 |
| message | `A.eval_` | `eval_do` | 1366 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1386 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1406 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1414 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1422 |
| message | `A.pr` | `pr_do` | 1427 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1440 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1451 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1461 |
| message | `A.pe` | `pe_do` | 1469 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1502 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1512 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1529 |
| message | `A.ue_state` | `ue_save` | 1540 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1561 |
| message | `A.inf` | `inf_do` | 1566 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1578 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1593 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1605 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1619 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1632 |
| message | `A.blv_state` | `blv_save` | 1638 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1654 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1660 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1668 |
| message | `A.cap` | `cap_do` | 1679 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1685 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1690 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1694 |
| message | `A.ab_name` | `ab_name` | 1699 |
| message | `A.ab_restype` | `ab_restype` | 1704 |
| message | `A.ab_per` | `ab_per` | 1710 |
| message | `A.ab_cost` | `ab_cost` | 1717 |
| message | `A.ab_max` | `ab_max` | 1724 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1733 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1740 |
| message | `A.sc` | `sc_do` | 1747 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1767 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1776 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1780 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1788 |
| message | `A.parl_state` | `ps_save` | 1793 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1804 |
| message | `A.reset_confirm` | `rs_do` | 1809 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1816 |
| message | `A.kick_confirm` | `kk_do` | 1821 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1829 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1834 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1838 |
| message | `A.mkey` | `mkey_do` | 1842 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1846 |
| message | `A.media` | `media_do` | 1851 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1860 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1864 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1870 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1880 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1886 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1890 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1902 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1907 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1912 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1922 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1926 |
| message | `A.slog` | `slog_do` | 1930 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1938 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1943 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1947 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1951 |
| message | `A.wipe_confirm` | `wa_do` | 1955 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1963 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1969 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 2012 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 2028 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 2031 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 2034 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 2037 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 2040 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 2044 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2060 |
| message | `A.modif_pct` | `mdf_save` | 2068 |
