-- 加载数据库
attach 'bangumi.db' as bangumi;
copy from database bangumi to memory;

-- 选择7分以上且评分人数超过1000的动画
select * 
    from bangumi.subject 
    where
        score > 7.0
        and (
            score_details['1'] +
            score_details['2'] +
            score_details['3'] +
            score_details['4'] +
            score_details['5'] +
            score_details['6'] +
            score_details['7'] +
            score_details['8'] +
            score_details['9'] +
            score_details['10']
        ) > 1000;
