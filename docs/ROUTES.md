# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 420 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 423 |
| message | `Command('start')` | `start` | 427 |
| message | `Reg.code` | `reg` | 467 |
| message | `Command('language')` | `language_command` | 493 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 498 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 507 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 510 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 513 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 519 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 524 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 530 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 536 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 543 |
| callback_query | `F.data == 'am_game'` | `am_game` | 552 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 559 |
| callback_query | `F.data == 'am_events'` | `am_events` | 564 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 570 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 576 |
| callback_query | `F.data == 'am_help'` | `am_help` | 582 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 593 |
| message | `Command('ping')` | `ping_cmd` | 600 |
| message | `Command('help')` | `helpm` | 609 |
| message | `F.text == '❓ راهنما'` | `helpm` | 609 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 622 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 659 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 669 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 677 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 683 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 687 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 709 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 720 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 727 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 746 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 760 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 767 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 780 |
| message | `P.missile_point` | `mp_do` | 785 |
| message | `P.missile_count` | `mc_do` | 793 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 824 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 832 |
| message | `P.march_src` | `march_src` | 844 |
| message | `P.march_dst` | `march_dst` | 851 |
| message | `P.march_hr` | `march_hr` | 858 |
| message | `P.march_forces` | `march_forces` | 866 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 912 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 918 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 922 |
| message | `P.tweet` | `tweet_do` | 928 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 952 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 957 |
| message | `P.add_role` | `role_do` | 961 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 975 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 982 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 988 |
| message | `P.tga` | `tga_do` | 992 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 1001 |
| message | `P.tga2` | `tga2_do` | 1005 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 1014 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1030 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1065 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1070 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1077 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1089 |
| message | `P.lq` | `lq_do` | 1094 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1103 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1109 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1117 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1122 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1131 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1140 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1147 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1155 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1161 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1167 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1173 |
| message | `A.opec_price` | `op_price` | 1178 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1190 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1208 |
| message | `A.shop_item` | `shop_save` | 1225 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1261 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1269 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1294 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1323 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1327 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1345 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1352 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1356 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1368 |
| message | `A.eval_` | `eval_do` | 1375 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1395 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1415 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1423 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1431 |
| message | `A.pr` | `pr_do` | 1436 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1449 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1458 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1464 |
| message | `A.pe` | `pe_do` | 1470 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1496 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1504 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1517 |
| message | `A.ue_state` | `ue_save` | 1526 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1544 |
| message | `A.inf` | `inf_do` | 1549 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1557 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1569 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1578 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1590 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1601 |
| message | `A.blv_state` | `blv_save` | 1607 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1621 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1627 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1635 |
| message | `A.cap` | `cap_do` | 1646 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1652 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1657 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1661 |
| message | `A.ab_name` | `ab_name` | 1666 |
| message | `A.ab_restype` | `ab_restype` | 1671 |
| message | `A.ab_per` | `ab_per` | 1677 |
| message | `A.ab_cost` | `ab_cost` | 1684 |
| message | `A.ab_max` | `ab_max` | 1691 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1700 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1707 |
| message | `A.sc` | `sc_do` | 1714 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1734 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1743 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1747 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1755 |
| message | `A.parl_state` | `ps_save` | 1760 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1771 |
| message | `A.reset_confirm` | `rs_do` | 1776 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1783 |
| message | `A.kick_confirm` | `kk_do` | 1788 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1796 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1801 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1805 |
| message | `A.mkey` | `mkey_do` | 1809 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1813 |
| message | `A.media` | `media_do` | 1818 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1827 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1831 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1837 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1847 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1853 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1857 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1869 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1874 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1879 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1889 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1893 |
| message | `A.slog` | `slog_do` | 1897 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1905 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1910 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1914 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1918 |
| message | `A.wipe_confirm` | `wa_do` | 1922 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1930 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1936 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1979 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 1995 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 1998 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 2001 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 2004 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 2007 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 2011 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2027 |
| message | `A.modif_pct` | `mdf_save` | 2035 |
