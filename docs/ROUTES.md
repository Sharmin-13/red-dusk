# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 396 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 399 |
| message | `Command('start')` | `start` | 403 |
| message | `Reg.code` | `reg` | 443 |
| message | `Command('language')` | `language_command` | 465 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 470 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 479 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 482 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 485 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 491 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 496 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 502 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 508 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 515 |
| callback_query | `F.data == 'am_game'` | `am_game` | 524 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 529 |
| callback_query | `F.data == 'am_events'` | `am_events` | 532 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 535 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 538 |
| callback_query | `F.data == 'am_help'` | `am_help` | 541 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 552 |
| message | `Command('ping')` | `ping_cmd` | 559 |
| message | `Command('help')` | `helpm` | 568 |
| message | `F.text == '❓ راهنما'` | `helpm` | 568 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 581 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 618 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 628 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 636 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 642 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 646 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 668 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 679 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 686 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 705 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 719 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 726 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 739 |
| message | `P.missile_point` | `mp_do` | 744 |
| message | `P.missile_count` | `mc_do` | 752 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 783 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 791 |
| message | `P.march_src` | `march_src` | 803 |
| message | `P.march_dst` | `march_dst` | 810 |
| message | `P.march_hr` | `march_hr` | 817 |
| message | `P.march_forces` | `march_forces` | 825 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 871 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 877 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 881 |
| message | `P.tweet` | `tweet_do` | 887 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 911 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 916 |
| message | `P.add_role` | `role_do` | 920 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 934 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 941 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 947 |
| message | `P.tga` | `tga_do` | 951 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 960 |
| message | `P.tga2` | `tga2_do` | 964 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 973 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 984 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1029 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1034 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1040 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1052 |
| message | `P.lq` | `lq_do` | 1057 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1066 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1071 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1079 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1083 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1090 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1098 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1103 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1109 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1113 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1119 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1124 |
| message | `A.opec_price` | `op_price` | 1129 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1141 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1159 |
| message | `A.shop_item` | `shop_save` | 1176 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1212 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1220 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1245 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1274 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1278 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1292 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1299 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1303 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1313 |
| message | `A.eval_` | `eval_do` | 1319 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1338 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1350 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1356 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1362 |
| message | `A.pr` | `pr_do` | 1367 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1375 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1384 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1390 |
| message | `A.pe` | `pe_do` | 1396 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1422 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1430 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1443 |
| message | `A.ue_state` | `ue_save` | 1452 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1470 |
| message | `A.inf` | `inf_do` | 1475 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1483 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1495 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1504 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1516 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1527 |
| message | `A.blv_state` | `blv_save` | 1533 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1547 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1553 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1561 |
| message | `A.cap` | `cap_do` | 1572 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1578 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1583 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1587 |
| message | `A.ab_name` | `ab_name` | 1592 |
| message | `A.ab_restype` | `ab_restype` | 1597 |
| message | `A.ab_per` | `ab_per` | 1603 |
| message | `A.ab_cost` | `ab_cost` | 1610 |
| message | `A.ab_max` | `ab_max` | 1617 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1626 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1633 |
| message | `A.sc` | `sc_do` | 1640 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1660 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1669 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1673 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1681 |
| message | `A.parl_state` | `ps_save` | 1686 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1697 |
| message | `A.reset_confirm` | `rs_do` | 1702 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1709 |
| message | `A.kick_confirm` | `kk_do` | 1714 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1722 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1727 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1731 |
| message | `A.mkey` | `mkey_do` | 1735 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1739 |
| message | `A.media` | `media_do` | 1744 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1753 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1757 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1763 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1773 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1779 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1783 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1795 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1800 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1805 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1815 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1819 |
| message | `A.slog` | `slog_do` | 1823 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1831 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1836 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1840 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1844 |
| message | `A.wipe_confirm` | `wa_do` | 1848 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1856 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1862 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1905 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 1921 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 1924 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 1927 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 1930 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 1933 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 1937 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 1953 |
| message | `A.modif_pct` | `mdf_save` | 1961 |
