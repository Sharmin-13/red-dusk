# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 396 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 399 |
| message | `Command('start')` | `start` | 403 |
| message | `Reg.code` | `reg` | 443 |
| message | `Command('language')` | `language_command` | 469 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 474 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 483 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 486 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 489 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 495 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 500 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 506 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 512 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 519 |
| callback_query | `F.data == 'am_game'` | `am_game` | 528 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 535 |
| callback_query | `F.data == 'am_events'` | `am_events` | 540 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 546 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 552 |
| callback_query | `F.data == 'am_help'` | `am_help` | 558 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 569 |
| message | `Command('ping')` | `ping_cmd` | 576 |
| message | `Command('help')` | `helpm` | 585 |
| message | `F.text == '❓ راهنما'` | `helpm` | 585 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 598 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 635 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 645 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 653 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 659 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 663 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 685 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 696 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 703 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 722 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 736 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 743 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 756 |
| message | `P.missile_point` | `mp_do` | 761 |
| message | `P.missile_count` | `mc_do` | 769 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 800 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 808 |
| message | `P.march_src` | `march_src` | 820 |
| message | `P.march_dst` | `march_dst` | 827 |
| message | `P.march_hr` | `march_hr` | 834 |
| message | `P.march_forces` | `march_forces` | 842 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 888 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 894 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 898 |
| message | `P.tweet` | `tweet_do` | 904 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 928 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 933 |
| message | `P.add_role` | `role_do` | 937 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 951 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 958 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 964 |
| message | `P.tga` | `tga_do` | 968 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 977 |
| message | `P.tga2` | `tga2_do` | 981 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 990 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1001 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1046 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1051 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1057 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1069 |
| message | `P.lq` | `lq_do` | 1074 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1083 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1088 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1096 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1100 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1107 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1115 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1120 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1126 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1130 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1136 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1141 |
| message | `A.opec_price` | `op_price` | 1146 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1158 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1176 |
| message | `A.shop_item` | `shop_save` | 1193 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1229 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1237 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1262 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1291 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1295 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1313 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1320 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1324 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1336 |
| message | `A.eval_` | `eval_do` | 1343 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1363 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1383 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1391 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1399 |
| message | `A.pr` | `pr_do` | 1404 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1417 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1426 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1432 |
| message | `A.pe` | `pe_do` | 1438 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1464 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1472 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1485 |
| message | `A.ue_state` | `ue_save` | 1494 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1512 |
| message | `A.inf` | `inf_do` | 1517 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1525 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1537 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1546 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1558 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1569 |
| message | `A.blv_state` | `blv_save` | 1575 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1589 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1595 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1603 |
| message | `A.cap` | `cap_do` | 1614 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1620 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1625 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1629 |
| message | `A.ab_name` | `ab_name` | 1634 |
| message | `A.ab_restype` | `ab_restype` | 1639 |
| message | `A.ab_per` | `ab_per` | 1645 |
| message | `A.ab_cost` | `ab_cost` | 1652 |
| message | `A.ab_max` | `ab_max` | 1659 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1668 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1675 |
| message | `A.sc` | `sc_do` | 1682 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1702 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1711 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1715 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1723 |
| message | `A.parl_state` | `ps_save` | 1728 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1739 |
| message | `A.reset_confirm` | `rs_do` | 1744 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1751 |
| message | `A.kick_confirm` | `kk_do` | 1756 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1764 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1769 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1773 |
| message | `A.mkey` | `mkey_do` | 1777 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1781 |
| message | `A.media` | `media_do` | 1786 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1795 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1799 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1805 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1815 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1821 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1825 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1837 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1842 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1847 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1857 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1861 |
| message | `A.slog` | `slog_do` | 1865 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1873 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1878 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1882 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1886 |
| message | `A.wipe_confirm` | `wa_do` | 1890 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1898 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1904 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1947 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 1963 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 1966 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 1969 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 1972 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 1975 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 1979 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 1995 |
| message | `A.modif_pct` | `mdf_save` | 2003 |
