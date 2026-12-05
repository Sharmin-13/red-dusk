# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 421 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 424 |
| message | `Command('start')` | `start` | 428 |
| message | `Reg.code` | `reg` | 468 |
| message | `Command('language')` | `language_command` | 494 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 499 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 508 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 511 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 514 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 520 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 525 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 531 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 537 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 544 |
| callback_query | `F.data == 'am_game'` | `am_game` | 553 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 560 |
| callback_query | `F.data == 'am_events'` | `am_events` | 565 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 571 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 577 |
| callback_query | `F.data == 'am_help'` | `am_help` | 583 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 594 |
| message | `Command('ping')` | `ping_cmd` | 601 |
| message | `Command('help')` | `helpm` | 610 |
| message | `F.text == '❓ راهنما'` | `helpm` | 610 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 623 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 660 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 670 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 678 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 684 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 688 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 710 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 727 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 734 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 753 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 767 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 774 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 787 |
| message | `P.missile_point` | `mp_do` | 792 |
| message | `P.missile_count` | `mc_do` | 800 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 832 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 840 |
| message | `P.march_src` | `march_src` | 852 |
| message | `P.march_dst` | `march_dst` | 859 |
| message | `P.march_hr` | `march_hr` | 866 |
| message | `P.march_forces` | `march_forces` | 874 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 918 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 924 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 928 |
| message | `P.tweet` | `tweet_do` | 934 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 958 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 963 |
| message | `P.add_role` | `role_do` | 967 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 981 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 988 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 994 |
| message | `P.tga` | `tga_do` | 998 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 1007 |
| message | `P.tga2` | `tga2_do` | 1011 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 1020 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1036 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1071 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1076 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1083 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1095 |
| message | `P.lq` | `lq_do` | 1100 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1109 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1115 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1123 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1128 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1137 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1146 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1153 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1161 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1167 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1173 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1179 |
| message | `A.opec_price` | `op_price` | 1184 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1197 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1215 |
| message | `A.shop_item` | `shop_save` | 1232 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1272 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1280 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1305 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1334 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1338 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1356 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1363 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1367 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1379 |
| message | `A.eval_` | `eval_do` | 1386 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1406 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1426 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1434 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1442 |
| message | `A.pr` | `pr_do` | 1447 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1460 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1471 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1481 |
| message | `A.pe` | `pe_do` | 1489 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1522 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1532 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1549 |
| message | `A.ue_state` | `ue_save` | 1560 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1581 |
| message | `A.inf` | `inf_do` | 1586 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1598 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1613 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1625 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1639 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1652 |
| message | `A.blv_state` | `blv_save` | 1658 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1674 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1686 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1702 |
| message | `A.cap` | `cap_do` | 1718 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1734 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1741 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1747 |
| message | `A.ab_name` | `ab_name` | 1752 |
| message | `A.ab_restype` | `ab_restype` | 1760 |
| message | `A.ab_per` | `ab_per` | 1766 |
| message | `A.ab_cost` | `ab_cost` | 1773 |
| message | `A.ab_max` | `ab_max` | 1780 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1791 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1801 |
| message | `A.sc` | `sc_do` | 1812 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1834 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1843 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1847 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1861 |
| message | `A.parl_state` | `ps_save` | 1866 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1886 |
| message | `A.reset_confirm` | `rs_do` | 1891 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1902 |
| message | `A.kick_confirm` | `kk_do` | 1907 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1916 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1921 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1928 |
| message | `A.mkey` | `mkey_do` | 1932 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1939 |
| message | `A.media` | `media_do` | 1944 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1953 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1958 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1971 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1981 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1987 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1992 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 2005 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 2011 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 2018 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 2028 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 2032 |
| message | `A.slog` | `slog_do` | 2036 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 2047 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 2052 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 2056 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 2060 |
| message | `A.wipe_confirm` | `wa_do` | 2064 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 2072 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 2078 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 2127 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 2145 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 2148 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 2151 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 2154 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 2157 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 2161 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2177 |
| message | `A.modif_pct` | `mdf_save` | 2185 |
