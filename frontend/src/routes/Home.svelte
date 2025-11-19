<script>
    import fastapi from "../lib/api";
    import { link } from "svelte-spa-router";
    import { page } from "../lib/store";
    // 날짜 표시 라이브러리
    import moment from 'moment/min/moment-with-locales'
    moment.locale('ko')
    let question_list = [];

    //페이징
    let size = 10;
    //let page = 0; 스토어 변수로 전환
    let total = 0;
    $: total_page = Math.ceil(total / size);
    // 백엔드 서버에 데이터 요청
    function get_question_list(_page) {
        let params = {
            page: _page,
            size: size,
        };
        fastapi("get", "/api/question/list", {}, (json) => {
            question_list = json.question_list;
            //페이징
            $page = _page;
            total = json.total;
        });
        /*fetch("http://127.0.0.1:8000/api/question/list").then(
            (response) =>{
                response.json().then((json)=>{
                    question_list = json
                })
            }
        )*/
    }
    // 반응형 기호 $ (page 값이 변경될 경우 함수 다시 호출)
   $: get_question_list($page);
</script>

<div class="container my-3">
    <table class="table">
        <thead>
            <tr class="table-dark">
                <th>번호</th>
                <th>제목</th>
                <th>작성일시</th>
            </tr>
        </thead>
        <tbody>
            {#each question_list as question, i}
                <tr>
                    <td>{i + 1}</td>
                    <td
                        ><a use:link href="/detail/{question.id}"
                            >{question.subject}</a
                        ></td
                    >
                    <td>{moment(question.create_date).format("YYYY년 MM월 DD일 a hh:mm")}</td>
                </tr>
            {/each}
        </tbody>
    </table>
    <!--페이징 start-->
    <ul class="pagination justify-content-center">
        <!-- 이전페이지 -->
        <li class="page-item {$page <= 0 && 'disabled'}">
            <button
                class="page-link"
                on:click={() => get_question_list($page - 1)}>이전</button
            >
        </li>
        <!-- 페이지번호 -->
        {#each Array(total_page) as _, loop_page}
            {#if loop_page >= $page - 5 && loop_page <= $page + 5}
                <li class="page-item {loop_page === $page && 'active'}">
                    <button
                        on:click={() => get_question_list(loop_page)}
                        class="page-link">{loop_page + 1}</button
                    >
                </li>
            {/if}
        {/each}
        <!-- 다음페이지 -->
        <li class="page-item {$page >= total_page - 1 && 'disabled'}">
            <button
                class="page-link"
                on:click={() => get_question_list($page + 1)}>다음</button
            >
        </li>
    </ul>
    <!--페이징 end-->
    <a use:link href="/question-create" class="btn btn-primary">질문 등록하기</a
    >
</div>
