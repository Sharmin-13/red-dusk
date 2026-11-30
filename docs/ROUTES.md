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
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 704 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 717 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 723 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 732 |
| message | `P.missile_point` | `mp_do` | 737 |
| message | `P.missile_count` | `mc_do` | 742 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 773 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 780 |
| message | `P.march_src` | `march_src` | 789 |
| message | `P.march_dst` | `march_dst` | 793 |
| message | `P.march_hr` | `march_hr` | 797 |
| message | `P.march_forces` | `march_forces` | 802 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 846 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 852 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 856 |
| message | `P.tweet` | `tweet_do` | 862 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 881 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 885 |
| message | `P.add_role` | `role_do` | 889 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 901 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 907 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 911 |
| message | `P.tga` | `tga_do` | 915 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 922 |
| message | `P.tga2` | `tga2_do` | 926 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 935 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 946 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 991 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 996 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1002 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1009 |
| message | `P.lq` | `lq_do` | 1014 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1023 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1028 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1036 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1040 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1047 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1055 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1060 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1066 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1070 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1076 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1081 |
| message | `A.opec_price` | `op_price` | 1086 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1098 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1116 |
| message | `A.shop_item` | `shop_save` | 1133 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1169 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1177 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1202 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1231 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1235 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1249 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1256 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1260 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1270 |
| message | `A.eval_` | `eval_do` | 1276 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1295 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1307 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1313 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1319 |
| message | `A.pr` | `pr_do` | 1324 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1332 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1341 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1347 |
| message | `A.pe` | `pe_do` | 1353 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1379 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1387 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1400 |
| message | `A.ue_state` | `ue_save` | 1409 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1427 |
| message | `A.inf` | `inf_do` | 1432 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1440 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1452 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1461 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1473 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1484 |
| message | `A.blv_state` | `blv_save` | 1490 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1504 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1510 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1518 |
| message | `A.cap` | `cap_do` | 1529 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1535 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1540 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1544 |
| message | `A.ab_name` | `ab_name` | 1549 |
| message | `A.ab_restype` | `ab_restype` | 1554 |
| message | `A.ab_per` | `ab_per` | 1560 |
| message | `A.ab_cost` | `ab_cost` | 1567 |
| message | `A.ab_max` | `ab_max` | 1574 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1583 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1590 |
| message | `A.sc` | `sc_do` | 1597 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1617 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1626 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1630 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1638 |
| message | `A.parl_state` | `ps_save` | 1643 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1654 |
| message | `A.reset_confirm` | `rs_do` | 1659 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1666 |
| message | `A.kick_confirm` | `kk_do` | 1671 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1679 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1684 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1688 |
| message | `A.mkey` | `mkey_do` | 1692 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1696 |
| message | `A.media` | `media_do` | 1701 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1710 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1714 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1720 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1730 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1736 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1740 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1752 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1757 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1762 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1772 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1776 |
| message | `A.slog` | `slog_do` | 1780 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1788 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1793 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1797 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1801 |
| message | `A.wipe_confirm` | `wa_do` | 1805 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1813 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1819 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1862 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 1878 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 1881 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 1884 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 1887 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 1890 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 1894 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 1910 |
| message | `A.modif_pct` | `mdf_save` | 1918 |
